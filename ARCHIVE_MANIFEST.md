# Archive Manifest

This file records which original artifacts were preserved in Git and which were intentionally excluded.

## Preserved

- `2501690.pdf` -> `paper/final_submission_2501690.pdf`
- `Abstract.md` -> `docs/abstract_notes.md`
- `模型和假设.md` -> `docs/model_assumptions_zh.md`
- `gpt精简的摩擦模型.md` -> `docs/wear_model_notes_zh.md`
- `2variables*.py` -> `src/`
- `2variables/` -> `results/parameter_sweep_2variables/`
- `plots/2variables/` -> `results/full_2variables_sweep/`
- `combined/` -> `results/combined_density_sweep/`
- selected top-level combined/density plots -> `results/key_figures/`
- selected simulation GIFs from `plots/` -> `results/representative_gifs/`

## Excluded As Intermediate Or Heavy

- `data/` (~2.0 GB): parameter-scan raw arrays and generated outputs.
- `gifs/` (~417 MB): full simulation GIF grid.
- `plots/` bulk frames: thousands of numbered frame images and duplicated result grids. The final 2-variable sweep and four representative GIFs were preserved separately.
- named draft PDFs: excluded to avoid publishing personal names and draft variants.
- `2025_MCM-ICM_Problems.zip` (~45 MB): official problem package, not needed for the project archive.
- saved web page files for the Great Wall image source: not needed for final reproduction.

## Local Cleanup Candidate

After the GitHub repository has been pushed and verified, the following original paths are the strongest deletion candidates:

- `data/`
- `gifs/`
- `plots/`

Together they account for roughly 2.5 GB of local storage.
