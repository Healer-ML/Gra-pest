<div align="center">

# Gra-Pest

### Pest-aware Cross-modal Alignment and Label-free Ranking Calibration for Crop Pest Image--Text Retrieval

</div>

Gra-Pest is a two-stage framework for fine-grained crop pest image--text retrieval. It combines **Pest-aware Retrieval Training (PRT)** with **Label-free Ranking Calibration (LRC)**.

## Framework

![Gra-Pest framework: PRT contains PCR and SDF; LRC contains RRF and CB.](assets/gra-pest-framework.png)

*Figure 1. Framework of Gra-Pest.*

| Stage | Module | Function |
| :--- | :--- | :--- |
| PRT | PCR | Pest-aware global and local image--text matching |
| PRT | SDF | Safe fine-grained reranking of hard candidates |
| LRC | RRF | Reciprocal rank fusion of frozen rankings |
| LRC | CB | Consistency-based boosting of reliable candidates |

## Reported setting

| Item | Value |
| :--- | :--- |
| Dataset | CCPRD: 6,527 images, 32,635 descriptions, 102 categories |
| Encoders | ResNet-50 and BERT-base-uncased |
| Input | 384 x 128 |
| Final result | **Rsum = 355.11** |

## Environment

```bash
conda env create -f environment.yml
conda activate gra-pest
python scripts/check_environment.py
```

Or run `pip install -r requirements.txt` in an existing Python environment.

## Availability

This public release contains the environment, configuration, framework figure, and data/weight interfaces. PCR, SDF, RRF, CB, model construction, training, and post-processing code are not released. [`core/implementation.py`](core/implementation.py) is intentionally empty and is not executable.

See [configs/release.yaml](configs/release.yaml) and [docs/AVAILABILITY.md](docs/AVAILABILITY.md) for the release scope. Please cite the associated Gra-Pest manuscript when using this material.
