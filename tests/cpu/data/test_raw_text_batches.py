"""Raw-text offline batches preserve the singleton bake's token and rejection policy."""

import random

import pytest
from datasets import Dataset
from tokenizers import Tokenizer, models, pre_tokenizers
from transformers import PreTrainedTokenizerFast

from halo.data.collators.packing import DataCollatorWithPacking
from halo.data.pipeline.coordinated_map import coordinated_pack
from halo.data.pipeline.rejected_rows import is_valid_example
from halo.data.pipeline.text_rows import build_text_batch_processor, build_text_row_processor
from halo.data.preprocessed.metadata import PreprocessingConfig
from halo.data.preprocessed.tokenization import tokenize_dataset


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
        expected = [row for row in expected if is_valid_example(row)]
        actual = batch({"body": values}).to_pydict()
        assert actual == {key: [row[key] for row in expected] for key in ("input_ids", "attention_mask")}
    assert batch({"body": [None, ""]}).num_rows == 0


@pytest.mark.parametrize("workers", [1, 2])
def test_bake_matches_scalar_map_and_collator(workers, tmp_path, monkeypatch):
    monkeypatch.setenv("HF_DATASETS_CACHE", str(tmp_path))
    backend = Tokenizer(models.WordLevel({"<unk>": 0, "<eos>": 1, "a": 2, "b": 3}, unk_token="<unk>"))
    backend.pre_tokenizer = pre_tokenizers.Whitespace()
    tokenizer = PreTrainedTokenizerFast(tokenizer_object=backend, eos_token="<eos>", pad_token="<unk>")
    values = [None] * 65 + ["a", "b b", "a b", "a " * 18, "a", "", "é", "   "] * 16
    source = Dataset.from_dict({"text": values, "labels": [123] * len(values)})
    config = PreprocessingConfig(
        model_name_or_path="test", mode="text", pack_sequences=True, max_length=8, num_proc=workers
    )
    actual = tokenize_dataset(source, tokenizer, config)
    expected = source.map(
        build_text_row_processor(tokenizer, 8, truncate=False), remove_columns=source.column_names
    ).filter(is_valid_example)
    assert expected.column_names == actual.column_names
    assert expected.features == actual.features
    assert actual.to_dict() == expected.to_dict()
    stock = coordinated_pack(expected, 8, num_proc=workers)
    candidate = coordinated_pack(actual, 8, num_proc=workers)
    assert stock.to_dict() == candidate.to_dict()
    collate = DataCollatorWithPacking(tokenizer)
    stock_batch = collate([stock[0], stock[-1]])
    candidate_batch = collate([candidate[0], candidate[-1]])
    assert stock_batch.keys() == candidate_batch.keys()
    for field in stock_batch:
        assert stock_batch[field].equal(candidate_batch[field])
    with pytest.raises(ValueError, match="Every example"):
        tokenize_dataset(source.select(range(32)), tokenizer, config)
