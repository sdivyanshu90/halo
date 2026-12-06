# ArrowFlow preprint

From this directory, run `python generate.py` with Matplotlib, then `tectonic main.tex`. The figure and table read the official result JSON files under the repository’s artifacts directory. The public preprint uses the unmodified NeurIPS 2026 style. The original checklist is in official/checklist.tex and the answered version is included in the paper.

The author package was retrieved from the [official 2026 call for papers](https://neurips.cc/Conferences/2026/CallForPapers) on December 6. The [download](https://media.neurips.cc/Conferences/NeurIPS2026/Formatting_Instructions_For_NeurIPS_2026.zip) contains both the style and checklist.
82473931e3ef710fcd3f4a8cd4119b9de32e56825f90f9e5a6d55f2d01b817d9  Formatting_Instructions_For_NeurIPS_2026.zip
c3fc2894e83d2517ca18b66741d6c595986d97957dc08ec08bb2125a7ec4555a  paper/neurips_2026.sty
780ba13c480f652dcc42e69ed61a752ce0ea270f15d332d4a45b059dabad84f6  paper/official/checklist.tex

The compiled PDF has 12 pages. The main text and its figures end on page 4, followed by references, supplementary material and the checklist. The figures use the measured repeats, per-stage clocks and sampled PSS records. The build used Tectonic and included a visual check of every page.
