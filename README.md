# Gra-pest: two-stage pest image--text retrieval

This repository is the public academic release accompanying the Gra-pest study.
It provides the experiment environment, release configuration, data and weight
interfaces, and a transparent description of the reported evaluation route.

## Release scope

The research implementation of the model, training objectives, rerankers, and
inference calibration is deliberately **not** distributed in this repository.
`core/implementation.py` is an intentionally empty placeholder.  This makes
the release boundary explicit: the repository must not be interpreted as a
complete, executable reproduction package or as containing the authors'
unreleased core implementation.

The public materials support environment inspection and documentation of the
experimental protocol.  Requests for the complete implementation, trained
weights, or AGR data should be directed to the corresponding author after the
paper's code-release policy permits distribution.

## Method overview

Gra-pest retrieves relevant pest descriptions for crop images in two stages:

1. **Stage-1 coarse ranking**: C2 establishes image--text alignment; C14
   refines the ordering of visually similar pest candidates through cross-slot
   listwise ranking.
2. **Stage-2 fine ranking**: H72/H82 perform safe teacher-distilled reranking
   for hard pest-description ambiguities.
3. **Inference calibration**: K53 performs reciprocal-rank fusion (RRF), and
   K70 applies consensus local boost (CB) to the top candidates.

The published encoder labels are **ResNet-50** for images and
**BERT-base-uncased** for text.  See [the release configuration](configs/release.yaml)
and [the availability statement](docs/AVAILABILITY.md).

| Evaluation route | Rsum |
| --- | ---: |
| C2 | 340.33 |
| C14 | 346.67 |
| H82 | 347.87 |
| K53 | 353.60 |
| Ours + K70 consensus | 355.11 |

## Environment setup

Create the reference Conda environment:

```bash
conda env create -f environment.yml
conda activate gra-pest
```

Or install into an existing Python environment:

```bash
pip install -r requirements.txt
python scripts/check_environment.py
```

The dependency files specify a public reference environment rather than an
archived binary environment for unreleased source code.  GPU execution requires
a PyTorch build compatible with the local CUDA driver.

## Data and pretrained weights

The AGR dataset, annotations, and pretrained BERT/ResNet assets are not
included.  Their expected interfaces are described in [data/README.md](data/README.md)
and [weights/README.md](weights/README.md).  Do not upload data, model
checkpoints, private paths, or experiment logs to this repository.

## Reproducibility and reporting

Please cite the associated paper when using the protocol or reported results.
Until bibliographic metadata is finalized, use the project name “Gra-pest” and
the repository URL.  The numerical results above document the verified route;
they are not produced by the empty placeholder implementation.
