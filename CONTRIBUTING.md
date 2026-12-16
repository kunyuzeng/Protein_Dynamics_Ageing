# Contributing to Refold Eval

For a metric bug, use a small example that shows the expected result by hand. Include the baseline column and the pair list if it affects the calculation. Report browser issues with the browser version and the last control you used.

For a proposed change, keep browser and CLI metric definitions aligned. Extend `test_evaluate.py` when a change affects the CLI output, and check the browser demo and both export formats. Please use synthetic data or published datasets in issues and patches.
