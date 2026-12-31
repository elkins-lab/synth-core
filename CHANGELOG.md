# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.3] - 2026-12-31

### Fixed
- On Python 3.14, NumPy 2.3.2 or later is now required. Older versions do not support Python 3.14 and can silently overwrite arrays that are still in use, giving wrong results ([numpy/numpy#28681](https://github.com/numpy/numpy/issues/28681)).

### Changed
- The noisy-map FSC test is strict again and seeded. It had been loosened to work around this bug.

## [0.1.2] - 2026-12-20

### Changed
- **`ruff` and `mypy` are pinned exactly** in the `dev` extra. Both were floors (`ruff>=0.3`), so a tool release could turn CI red with no change to the code — and did: ruff 0.17 added rules that failed this repository's untouched source on every platform.

### Removed
- **`scipy` is no longer a dependency.** It was declared but never imported: the only use of scipy anywhere in the repository was the requirement itself. Every environment installing synth-core was pulling it for nothing, which matters most for the conda package, where it would have been installed into each downstream environment as well.

### Fixed
- Import order, `__all__` order, and a test that unpacked the frequency axis from `compute_fsc` and never used it. That value is now checked — one frequency per shell, non-negative and ascending — rather than silenced.

### Added
- **MIT licence.** The project had no licence at all: no `LICENSE` file, no `license` field, no classifier and no mention in the README. By default that reserves all rights, so nobody could redistribute it — which blocked packaging for conda-forge, and left synth-nmr (MIT) depending on a package that could not legally be redistributed with it. `LICENSE` is now declared through `license` and `license-files`, so it travels in the wheel and the sdist as well as the repository.

## [0.1.1] - 2026-06-07

### Changed
- Maintenance release: General updates, dependency pins, and CI/CD workflow improvements.
