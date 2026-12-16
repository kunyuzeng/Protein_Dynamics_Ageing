# Refold Eval

Compare models on the same protein sites. Refold Eval measures prediction error and whether each model correctly ranks the sites that change more.

**[Open the web tool](https://kunyuzeng.github.io/Protein_Dynamics_Ageing/)** · [Download for offline use](./Refold%20Eval%20v0.3.6.zip) · [Changelog](./CHANGELOG.md)

## Quick start

1. Open the web tool and choose **Try the demo**.
2. For your own comparison, import a CSV with `protein,site,group,observed` and two or more prediction columns. Start from [example_predictions.csv](./example_predictions.csv).
3. Choose the baseline, run the comparison, and export your results. Use [example_pairs.csv](./example_pairs.csv) to see how to restrict evaluation to specific pairs.

Files are processed in the browser. For offline use, unzip the download and open `index.html`.

## Python

Python 3.10 or newer; no extra packages. In a clone of this repository:

```bash
python evaluate.py example_predictions.csv baseline local --pairs example_pairs.csv --out report.json
python -m unittest test_evaluate.py
```

The example uses synthetic data. It gives pair accuracy **0.25** for baseline and **1.00** for local. Compare the complete output with [example_results.json](./example_results.json).

## Metrics and public benchmarks

Each protein has equal weight. MAE and RMSE describe the size of prediction errors. Pair accuracy measures ordering within each protein. Intervals for model differences use a paired bootstrap over the groups in the input CSV. Use held-out predictions and give related proteins the same group identifier.

[Public benchmarks](./RESEARCH.md) collects three additional analyses, with input sources, code and evaluation summaries.

The web page also displays a separate [rat refolding benchmark](https://kunyuzeng.github.io/Protein_Dynamics_Ageing/#benchmark) with [aggregate results](./public-benchmark-2026-12-16.json). Its source datasets are the [age contrast](https://zenodo.org/records/13795774) and [young refolding measurements](https://zenodo.org/records/15103402).

## Feedback

[Open an issue](https://github.com/kunyuzeng/Protein_Dynamics_Ageing/issues/new) with what you expected, what happened, and a small synthetic or public CSV that reproduces it. Include your browser or Python version. See [Contributing](./CONTRIBUTING.md).

The original [Protein Dynamics and Ageing project archive](https://github.com/kunyuzeng/Protein_Dynamics_Ageing/releases/tag/archive-2026-12-07) is available under Releases.
