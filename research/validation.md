# CPU validation

All test jobs ran in the stock Halo 1.3.0 image with the participant sources on the import path.

| Suite | Recorded outcome |
| --- | --- |
| Final changed fixtures and CPU test conventions | [45 passed, 72 warnings, 28 subtests passed in 69.61s (0:01:09)](../artifacts/release-fixtures/fixtures.txt) |
| Final lint | [All checks passed!](../artifacts/release-fixtures/ruff.txt) |
| Full CPU conventions | [3 failed, 767 passed, 38 warnings, 4177 subtests passed in 836.15s (0:13:56)](../artifacts/release-suite/conventions.txt) |
| Preprocessing and packed collator with public tokenizer caches | [44 passed, 48 warnings in 83.13s (0:01:23)](../artifacts/release-suite/preprocessing.txt) |
| Stock control for the GPT-OSS routing assertion | [1 failed, 18 warnings in 33.69s](../artifacts/release-suite/base-control.txt) |

The first convention runs caught a missing pytest entry point in the new test file. The release fixes that issue. The GPT-OSS expert-parallel routing assertion also failed on the untouched base in an isolated control. The final lint and fixture job includes the module-scope import correction. See the individual archives for warnings, skips and full failure messages.

The broader run exported OMP_NUM_THREADS=1 and MKL_NUM_THREADS=1. Two caller-export cases failed in the Gloo thread harness under those settings. On the final sources with the image's native thread settings, all four parameterizations passed, including both failing cases. Eight unrelated cases in that file were deselected. [Native-settings thread control](../artifacts/thread-control/fixtures.txt).
