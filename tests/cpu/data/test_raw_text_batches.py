"""Raw-text offline batches preserve the singleton bake's token and rejection policy."""

import random

import pytest
from tokenizers import Tokenizer, models, pre_tokenizers
from transformers import PreTrainedTokenizerFast

from halo.data.pipeline.text_rows import build_text_batch_processor, build_text_row_processor


@pytest.mark.parametrize("truncate", [False, True])
@pytest.mark.parametrize("append_eos", [False, True])
def test_batch_matches_single_documents(truncate, append_eos):
    backend = Tokenizer(models.WordLevel({"<unk>": 0, "<eos>": 1, "a": 2, "é": 3}, unk_token="<unk>"))
    backend.pre_tokenizer = pre_tokenizers.Whitespace()
    tokenizer = PreTrainedTokenizerFast(tokenizer_object=backend, unk_token="<unk>", eos_token="<eos>")
    rng = random.Random(47)
    texts = [None, "", 123, "   ", "é", "a a a", "a a a a", "a " * 2000, "🚀"]
    texts.extend(" ".join(rng.choices(["a", "é", "猫"], k=rng.randrange(12))) for _ in range(97))
    options = {
        "tokenizer": tokenizer,
        "max_length": 4,
        "text_field": "body",
        "append_eos": append_eos,
        "truncate": truncate,
    }
    single = build_text_row_processor(**options)
    batch = build_text_batch_processor(**options)
    for offset in range(0, len(texts), 32):
        values = texts[offset : offset + 32]
        expected = [single({"body": text}) for text in values]
        actual = batch({"body": values})
        assert actual == {key: [row[key] for row in expected] for key in ("input_ids", "attention_mask")}
    assert batch({"body": [None, ""]}) == {"input_ids": [[0], [0]], "attention_mask": [[0], [0]]}


def test_sliced_chunk_validity_matches_raw_text_oracle():
    import pyarrow as pa

    from halo.data.pipeline.rejected_rows import is_valid_example
    from halo.data.preprocessed.tokenization import _raw_text_validity

    masks = pa.array([[1, 1], [], [0], [1], [1, 1, 1], []], type=pa.list_(pa.int8()))
    chunks = pa.chunked_array([masks.slice(1, 3), masks.slice(4)])
    table = pa.table({"attention_mask": chunks})
    expected = [is_valid_example({"input_ids": [0] * len(m), "attention_mask": m}) for m in chunks.to_pylist()]
    assert _raw_text_validity(table) == expected
