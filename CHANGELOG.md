# Changelog

All notable changes to this project are documented here. The format is based on
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project uses
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Agent integration layer: a Claude skill (`SKILL.md`), an MCP server, a man
  page and docs.

### Fixed
- `SKILL.md` JSON keys and the description of depth and synthesis behavior.

## [1.0.2] - 2026-03-16

### Fixed
- CI: pin setuptools to 69.5.1 so the PyPI upload is accepted.
- CI: correct the license metadata format and simplify the GitHub Packages job.

## [1.0.1] - 2026-03-16

### Added
- CI deployments for PyPI and GitHub Packages.
- MIT license classifier.

### Fixed
- PyPI badge now uses shields.io.

## [1.0.0] - 2026-03-16

### Added
- Research CLI powered by the Perplexity Sonar API, with an OpenRouter fallback.
- Research engine with quick, deep and synthesis modes, including automatic
  query classification (`--auto`) and iterative gap analysis for deep research.
- Type-safe request builder covering the full API parameter set.
- Install script.

[Unreleased]: https://github.com/kleinpanic/pplx-research/compare/v1.0.2...HEAD
[1.0.2]: https://github.com/kleinpanic/pplx-research/compare/v1.0.1...v1.0.2
[1.0.1]: https://github.com/kleinpanic/pplx-research/releases/tag/v1.0.1
[1.0.0]: https://github.com/kleinpanic/pplx-research/commits/v1.0.1
