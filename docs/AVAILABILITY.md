# Code and material availability

This public repository releases the environment specification, paper-facing
configuration, and documented data/weight interfaces for Gra-pest.  The
following are intentionally not included:

- model architecture and graph-construction implementation;
- training, distillation, listwise reranking, and inference-calibration code;
- AGR images, annotations, text corpus, checkpoints, and experimental logs;
- internal machine paths and any access credentials.

`core/implementation.py` is retained as an empty placeholder solely to make
the omission unambiguous.  It is not a runnable substitute for the research
code.  This separation prevents an incomplete implementation from being
represented as reproducible source code, while preserving the environmental and
protocol information appropriate for the academic release.
