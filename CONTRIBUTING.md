
# Contributing & Branch Strategy

## Branches
- `main`: protected, release-ready. CI builds the thesis PDF on push.
- `develop`: default integration branch.
- Feature branches: `feat/<topic>-<short-desc>` (e.g., `feat/kets-liquidity-calibration`)
- Fix branches: `fix/<scope>-<short-desc>`
- Docs branches: `docs/<area>`

## Workflow
1. Create a feature branch from `develop`.
2. Commit small, focused changes; reference issues if any.
3. Open a PR into `develop` using the PR template.
4. After review/approval, squash-merge into `develop`.
5. Periodically merge `develop` → `main` for tagged releases.

## Commit Style
- Conventional commits encouraged: `feat: ...`, `fix: ...`, `docs: ...`, `chore: ...`

## Data Hygiene
- Place raw datasets in `raw_data/` (never commit proprietary data).
- Only commit processed/derived data that’s safe to share.
- Figures are auto-included via `tools/autogen_assets.py`.

## Local Build
```bash
cd Environmental_Finance_Thesis/0_Documentation/ThesisTemplate
python tools/autogen_assets.py
latexmk -xelatex main.tex
```
