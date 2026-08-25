# Gra-Pest: Pest-aware Cross-modal Alignment and Label-free Ranking Calibration for Crop Pest Image--Text Retrieval

This repository is the public academic companion for **Gra-Pest**, a two-stage framework for fine-grained crop pest image--text retrieval. It releases the environment specification, paper-facing configuration, framework figure, and data/weight interfaces. The model and optimization implementation are not released at this stage; see [Code availability](#code-availability).

## Framework overview

![Overview of Gra-Pest. Given paired crop-pest images and descriptions, PRT learns pest-aware cross-modal retrieval through PCR and SDF; LRC calibrates the frozen rankings using RRF and CB.](assets/gra-pest-framework.png)

*Figure 4. Overview of Gra-Pest. Given paired crop-pest images and descriptions, the visual encoder selects pest and context nodes, aggregates them with a graph encoder, and augments the global representation with a real-crop branch. The text encoder constructs keyword-weighted semantic slots. Stage I combines global and local matching in PCR and refines hard candidates through SDF. Stage II calibrates frozen score matrices using bidirectional reciprocal-rank fusion (RRF) and consistency-based boosting (CB).*

## Method

Gra-Pest comprises **Pest-aware Retrieval Training (PRT)** followed by **Label-free Ranking Calibration (LRC)**:

| Stage | Module | Role in crop-pest retrieval |
| --- | --- | --- |
| PRT | Pest-aware Cross-modal Retrieval (**PCR**) | Separates localized pest evidence from crop/scene context, encodes pest descriptions as semantic slots, and combines global and local cross-modal matching. |
| PRT | Safe Distillation Fine-grained Reranking (**SDF**) | Conservatively refines difficult candidates, such as visually similar pests sharing host plants or background appearances. |
| LRC | Reciprocal Rank Fusion (**RRF**) | Fuses complementary frozen ranking evidence from both retrieval directions without model updates. |
| LRC | Consistency-based Boosting (**CB**) | Promotes top candidates that are consistently supported across retrieval branches. |

For an image--text collection \(\mathcal{D}\), the paper defines the two-stage route as

\[
\{\mathbf{S}^{(q)}\}_{q=1}^{Q}=\operatorname{SDF}(\operatorname{PCR}(\mathcal{D})),
\qquad
\mathbf{S}^{\mathrm{final}}=\operatorname{CB}\!\left(\operatorname{RRF}(\{\mathbf{S}^{(q)}\}_{q=1}^{Q})\right),
\]

where \(\{\mathbf{S}^{(q)}\}_{q=1}^{Q}\) are frozen score matrices retained from PRT. LRC adjusts ranking structure without additional annotations or model-parameter updates.

The paper uses **ResNet-50** as the visual encoder and **BERT-base-uncased** as the text encoder. The experimental input resolution is \(384\times128\).

## Experimental setting and reported results

Experiments use the locally annotated release of the Crop Pest Cross-modal Retrieval Dataset (CCPRD), comprising 6,527 images from 102 pest categories and 32,635 associated descriptions. Each image has five descriptions. The reported test-set progression is:

| Setting | Rsum |
| --- | ---: |
| PRT | 347.87 |
| PRT + RRF | 353.60 |
| Gra-Pest (PRT + RRF + CB) | **355.11** |

These values are reported results from the complete research implementation; they cannot be regenerated from the public placeholder package below.

## Environment

Create the public reference environment:

```bash
conda env create -f environment.yml
conda activate gra-pest
python scripts/check_environment.py
```

Alternatively:

```bash
pip install -r requirements.txt
python scripts/check_environment.py
```

The dependency files describe a portable reference environment. GPU execution requires a PyTorch build compatible with the installed CUDA driver.

## Data and pretrained weights

CCPRD images, captions, annotations, pretrained encoder assets, fine-tuned weights, and experimental logs are not included. Their expected handling is documented in [data/README.md](data/README.md) and [weights/README.md](weights/README.md). Please keep all such material outside the Git working tree.

## Code availability

The source code for PCR, SDF, RRF, CB, model construction, training, and post-processing is deliberately withheld. The file [`core/implementation.py`](core/implementation.py) is an intentionally empty placeholder and must not be interpreted as executable research code. This clearly distinguishes the public documentation release from a complete reproducibility package and prevents an incomplete implementation from being misrepresented as a runnable method.

See [docs/AVAILABILITY.md](docs/AVAILABILITY.md) for the complete release boundary. Please cite the associated Gra-Pest manuscript when using its protocol, figure, or reported results.
