# Existing mechanisms relevant to the raw-text pilot

Reviewed December 6, 2026, before the A/A result.

| Mechanism | Overlap and remaining question |
| --- | --- |
| [Apache Arrow variable-size list layout](https://arrow.apache.org/docs/format/Columnar.html#variable-size-list-layout) | Nested integer lists already have an offsets representation. A new format would require evidence that Halo loses this advantage at a specific boundary. |
| [Hugging Face Datasets and Arrow](https://huggingface.co/docs/datasets/about_arrow) | Datasets already provides memory-mapped Arrow storage. The cost of a Python row callback depends on which fields it decodes and how the dataset is formatted. |
| [Halo coordinated packing](https://github.com/whitecircle/halo/blob/b33183caa566f75af85d7d9d71b53f28ac91bd47/halo/data/pipeline/coordinated_map.py) | Halo already sends whole Arrow-formatted slices to its TRL packer and keeps packing batches independent of worker boundaries. Merely adopting Arrow or increasing workers duplicates capabilities of the baseline. |
| [Halo offline preprocessing](https://github.com/whitecircle/halo/blob/b33183caa566f75af85d7d9d71b53f28ac91bd47/halo/data/preprocessed/preparation.py) | The stock pipeline already publishes tokenized and packed artifacts for reuse. A shorter bake would reduce preparation time per newly built artifact. Any benefit over repeated epochs depends on how often the artifact is rebuilt. |

The open question is how much wall time the production path spends recovering row validity or converting buffers, after accounting for required tokenization, packing and readback. The A/A establishes repeatability for a later comparison. It cannot by itself establish attribution or novelty.
