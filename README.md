# MCM 2025 Stair Wear Modeling

This repository archives the final modeling work for an MCM/ICM project on inferring historical stair usage from wear patterns.

The central question is how stair-tread depressions can be used to infer footfall volume, walking direction, and pedestrian flow patterns. The project combines tribology, inverse modeling, and crowd simulation.

## Core Ideas

1. Wear volume is proportional to accumulated footfalls.
   We use Archard's wear equation to relate material hardness, normal force, sliding distance, and wear volume.

2. Wear distribution is a convolution.
   The observed tread-wear field is modeled as the convolution of a footfall-location distribution with a single-step wear kernel. Regularized deconvolution can recover the latent footfall distribution.

3. Pedestrian flow creates distinguishable spatial phases.
   Molecular-dynamics-style crowd simulation is used to connect stair width, one-way or two-way walking, side-by-side movement, and collective flow to different tread-wear patterns.

## Repository Layout

- `paper/final_submission_2501690.pdf`: final anonymized submission PDF.
- `docs/`: working notes for the abstract, assumptions, and wear model.
- `src/`: Python scripts used to assemble parameter-sweep figures and comparison plots.
- `results/key_figures/`: selected final figures.
- `results/parameter_sweep_2variables/`: compact 2-variable result grid.
- `results/full_2variables_sweep/`: larger final 2-variable sweep grid from the original `plots/2variables/` folder.
- `results/combined_density_sweep/`: compact density-sweep plots.
- `results/representative_gifs/`: a small set of representative simulations.
- `ARCHIVE_MANIFEST.md`: what was intentionally excluded from Git because it is large or intermediate.

## Data Policy

The original working folder contained about 2.6 GB. Most of that was generated data:

- large `.npy` scan outputs in `data/`
- full-grid GIF simulations in `gifs/`
- thousands of frame images in `plots/`

Those artifacts are treated as intermediate outputs. The repository keeps the final paper, model notes, scripts, and compact representative results. This keeps the project understandable without preserving every generated file locally.

## Reproducing Figures

The scripts in `src/` depend on:

- Python 3
- NumPy
- Pillow

The historical scripts were kept close to the original working versions, with filenames normalized for Git use. They may assume local input/output directories from the original experiment layout, so they are best read as archival/reproduction scripts rather than a polished package.

## Privacy Note

Named draft PDFs from the original working folder were not included by default. The final submission PDF is the anonymized team-number version.
