# Enveda CASMI 2026 — Molecule ID From Mass Spectra (working code and retrospective)

Code and a retrospective from one solo entry in the Kaggle competition
[Enveda CASMI 2026 - Molecule ID From Mass Spectra](https://www.kaggle.com/competitions/enveda-CASMI26-molecule-id-mass-spectra)
(metric: MRR@25).

**This is not a winning solution.** The entry finished at private 0.362, rank 3,213 of 7,276
(public 0.526); the bronze line was 0.374. The two final submissions were unmodified copies of
public notebooks, so **the code in this repository did not produce the final score** and
cannot reproduce it. The repository is published as a record of what was built and of what
went wrong. Start with [`docs/retrospective.md`](docs/retrospective.md) (Japanese).

## What is here

| Path | Contents |
|---|---|
| `docs/retrospective.md` | Post-competition retrospective: results of all 18 submissions (public vs private), what the top teams did, what this entry got wrong, what to change next time |
| `scripts/validate/` | Local MRR@25 scorer and submission format check |
| `scripts/cv/`, `scripts/local_eval/`, `scripts/bench/` | Holdout construction and a local evaluation pipeline |
| `scripts/features/`, `scripts/ranker/` | Feature tables and LightGBM rankers for candidate re-ranking |
| `scripts/train/`, `scripts/engine2/` | Local (re)training of fingerprint models and scorers, incl. resumable Apple-MPS ports of public training scripts |
| `scripts/kaggle/`, `scripts/submit/` | Generators for Kaggle notebooks and submissions |
| `scripts/research/`, `scripts/eda/`, `scripts/ship/` | One-off analyses and checks |
| `tests/` | pytest suite for the above |

## What is not here

- **Competition data and model weights.** Nothing from `train.parquet` / `test.parquet`, no
  derived molecule lists, no checkpoints.
- **Copies of other participants' notebooks.** The private working repository kept generated
  notebooks built from public notebooks; they are not republished here.
- **Third-party code whose license was not verified.** Three engine files taken from public
  notebooks (`scripts/engine2/eng/`), the own scripts that ported functions from them, and
  `scripts/validate/casmi_metric_official.py` (a copy of the competition's metric notebook
  cell) are omitted. Scripts and tests that import them do not run in this archive; see
  `NOTICE`.
- **Working notes.** Experiment logs, research notes, plans and the issue/PR history stay
  private. References such as `#152` or `PR #299` in comments and strings point to that
  private tracker and cannot be followed.

## State of the code

This is an as-is archive of working code, not a library.

- Many scripts assume the author's directory layout. Absolute home-directory paths were
  replaced with the placeholder `/Users/USER`; such scripts need their paths edited before
  they run.
- Comments and docstrings are mostly in Japanese.
- Scripts under `scripts/kaggle/` and `scripts/submit/` expect notebooks, Kaggle datasets or
  intermediate files that are not included.
- Most of the code was written by AI coding agents under the author's direction.

## Tests

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements-dev.txt
python -m pytest -q
```

Tests that need files which are not published (working records, generated notebooks, or the
omitted third-party files) are skipped with a reason; the main list is in `conftest.py`. A
few more tests skip themselves when local data or outputs are absent. The tests that run use
synthetic data.

## License

Own code is under the MIT License (`LICENSE`). Third-party files and the files derived from
them are under Apache-2.0; `NOTICE` lists them, and the license text is in
`LICENSES/Apache-2.0.txt`.
