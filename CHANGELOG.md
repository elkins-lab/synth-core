# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.2] - 2026-12-20

### Added
- **MIT licence.** The project had no licence at all: no `LICENSE` file, no `license` field, no classifier and no mention in the README. By default that reserves all rights, so nobody could redistribute it — which blocked packaging for conda-forge, and left synth-nmr (MIT) depending on a package that could not legally be redistributed with it. `LICENSE` is now declared through `license` and `license-files`, so it travels in the wheel and the sdist as well as the repository.

## [0.1.1] - 2026-06-07

### Changed
- Maintenance release: General updates, dependency pins, and CI/CD workflow improvements.
