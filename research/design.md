# Data preparation at the participant base

Source revision b33183caa566f75af85d7d9d71b53f28ac91bd47. The Qwen A/A uses this same public commit as both arms. The participant pilot registration adds only documentation and manifest fields.

| Boundary | Stock behavior relevant to the hypothesis |
| --- | --- |
| Input | The reference driver fetches a pinned parquet slice. The recipe selects raw text, the HF tokenizer, appended EOS, packed sequences, BFD and a maximum packed length of 4096. |
| Row map | In halo/data/pipeline/text_rows.py, build_text_row_processor rejects empty or non-string text with a typed sentinel, tokenizes without truncation for packing, appends EOS when configured, and constructs an attention mask. |
| Selection | In halo/data/preprocessed/tokenization.py, tokenize_dataset maps, calls _drop_rejected_rows and handles baked labels. The filter uses is_valid_example. A split that loses every row raises. |
| Packing | In halo/data/pipeline/coordinated_map.py, coordinated_pack removes the attention mask, passes Arrow-formatted slices to the TRL packer, and divides work on whole input batches so worker boundaries preserve output order. This path already uses columnar storage. |
| Artifact | In halo/data/preprocessed/preparation.py, preprocess_dataset records metadata and calls _write_artifact. The kit reloads the train split, checks its metadata and computes ordered digests. The timed interval includes readback. |
| Training | The packed collator derives batch metadata from packed rows. This CPU benchmark ends at artifact readback. Trainer-step savings require separate measurement. |

The mask exists before filtering and disappears before packing. A profile should distinguish time spent deciding row validity from time spent materializing lists to make that decision. Tokenizer computation shares the row-map span with output construction. A large row-map span alone does not quantify removable work. Keep the existing sentinel, all-rejected failure, original order, EOS policy and packed document boundaries in the differential oracle.
