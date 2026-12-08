# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Add an integration test suite that scrapes the Git docs, checks the ZIM with
  zimcheck and runs in the Tests workflow and every day (#72)

### Fixed

- Fix prettier and eslint check in zimui QA CI (#59)
- Generate a landing page for documents that DevDocs ships without one, e.g. PowerShell (#51, #73)
- Keep image actions available in readers by removing `-webkit-touch-callout: none` from DevDocs CSS (#71)

## [0.2.1] - 2025-02-26

### Fixed

- Stop scraper from finishing ZIM when bad exception arises. (#55)

## [0.2.0] - 2024-11-14

### Added

- Syntax highlighting matching DevDocs. (#30)
- Support for setting a custom icon for produced ZIM files. (#32)

### Changed

- Page navigation is now dynamically rendered reducing file sizes. (#24, #31)
- The `--slug` flag now supports comma delimited values. (#28)
- Dependencies update (#38)

## [0.1.0] - 2024-09-27

### Added

- Initial version
