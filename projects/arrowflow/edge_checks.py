"""Re-run the saved scalar/batch equivalence screen with the pinned public tokenizers.

Run python -m projects.arrowflow.edge_checks from the checkout in the Halo image.
Only tokenizer assets are downloaded. The references come from the saved benchmark.
"""

import hashlib
import json
import random
import sys
from pathlib import Path

import datasets
import pyarrow as pa
import tokenizers
import transformers
from huggingface_hub import snapshot_download

from halo.data.pipeline.rejected_rows import is_valid_example
from halo.data.pipeline.text_rows import build_text_batch_processor, build_text_row_processor, supports_text_batches
from halo.data.preprocessed.metadata import PreprocessingConfig
from halo.data.preprocessed.prepare_dataset_tool import load_tokenizer
from halo.data.preprocessed.tokenization import _raw_text_validity


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so row checks are active")
    path = Path(__file__).resolve().parents[2] / "artifacts/arrowflow/screen.json"
    expected = json.loads(path.read_text())
    models = expected["models"]
    timings = {"version": {m.__name__: m.__version__ for m in (transformers, tokenizers, pa, datasets)}, "models": {}}
    for key, m in models.items():
        p = snapshot_download(
            m["model"]["id"],
            revision=m["model"]["revision"],
            allow_patterns=["*.json", "*.model", "*.txt", "*.py", "*.tiktoken", "*.jinja"],
            max_workers=2,
            token=False,
        )
        t = load_tokenizer(
            PreprocessingConfig(model_name_or_path=p, mode="text", pack_sequences=True, max_length=4096, num_proc=1)
        )
        row = {
            "type": type(t).__name__,
            "supported": supports_text_batches(t),
            "eos": t.eos_token_id,
            "model": m["model"],
        }
        timings["models"][key] = row
        assert row["supported"], key
        texts = [
            "",
            None,
            42,
            " ",
            False,
            [],
            "\n\t\r",
            "  a  a  b",
            "Hi🌿",
            "中文",
            "विद्या",
            "لَا",
            "\x00",
            "e\u0301",
            "foo<br/>",
            "\u200b",
            "\ue000",
            "😀🇮🇳",
            "\ufffd",
            "x" * 17000,
            "東京 " * 3820,
            "αb\r\nc   ",
        ]
        texts += list(t.all_special_tokens[:12]) + ["x" + v + " y" for v in t.all_special_tokens[:8]]
        rng = random.Random(27035)
        texts += ["".join(rng.choices(" 𐍈0öz∑🙂_%🇮🇳  \\ 123456789\nέ", k=rng.randrange(250))) for i in range(101)]
        dig = hashlib.sha256()
        n = 0
        for cap in (1, 7, 4096):
            for append in (True, False):
                for cut in (True, False):
                    args = (t, cap, "text", append, cut)
                    fn = build_text_batch_processor(*args)
                    single = build_text_row_processor(*args)
                    for i in range(0, len(texts), 32):
                        xs = texts[i : i + 32]
                        got = fn({"text": xs})
                        want = [single({"text": x}) for x in xs]
                        assert got.to_pylist() == want, (key, cap, append, cut, i)
                        assert _raw_text_validity(got) == [is_valid_example(d) for d in want]
                        assert got["input_ids"].type == pa.list_(pa.int32()) and got[
                            "attention_mask"
                        ].type == pa.list_(pa.int8())
                        dig.update(got.to_batches()[0].serialize().to_pybytes())
                        n += len(xs)
        row["checked"] = n
        row["digest"] = dig.hexdigest()
        assert row == m, (key, row, m)
        sys.stdout.write(f"{key} passed {n} comparisons\n")


if __name__ == "__main__":
    main()
