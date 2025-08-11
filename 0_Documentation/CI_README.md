
# Continuous Integration (CI) – Thesis PDF

This repository includes a GitHub Actions workflow that:
1. Installs Python + minimal TeX Live (XeLaTeX, biber, CJK fonts)
2. Runs the auto-generation script for figures/tables
3. Compiles the LaTeX thesis
4. Publishes `main.pdf` as a build artifact

## How to use
- Push the folder `Environmental_Finance_Thesis/` to a GitHub repo (preserving paths).
- On every push, the workflow will build and upload `main.pdf`.
- You can also trigger it manually via the **Actions** tab (workflow: "Build Thesis PDF").
