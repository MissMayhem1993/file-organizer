# AGENTS.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Project overview

This repository contains a Python command-line tool that organizes files in a target directory into subfolders based on file type. It is intended as a small automation/learning project using only the Python standard library (`os`, `shutil`, `pathlib`) and a simple CLI.

The behavior, as described in `README.md`, is:
- Scan a target folder
- Detect file types by extension
- Create category folders if they do not already exist
- Move files into categorized subfolders such as `Images/`, `Documents/`, `Audio/`, `Video/`, `Archives/`, and `Other/`

## Repository structure and key components

As of now, the repository only contains:
- `README.md` – high-level description of the project and its intended behavior

The README assumes a main script named `file_organizer.py` that should live at the repository root and act as the CLI entrypoint. When working in this repo:
- Look for (or create) `file_organizer.py` at the root as the primary entrypoint.
- Keep the core logic separated conceptually into:
  - Scanning a target directory
  - Determining a category for each file based on its extension
  - Ensuring category directories exist
  - Moving files into the appropriate category directory

If the implementation grows, prefer adding new modules (for example, a module for categorization and a module for CLI/argument parsing) rather than putting all logic into the entry script. Update this file to reflect any such structure.

## Commands

From the repository root (`file-organizer` when cloned on disk), the main command described by the README is:

```bash
cd file-organizer
python3 file_organizer.py
```

Notes:
- Ensure you are using Python 3.
- Use a non-critical test folder with sample files when experimenting; avoid running the organizer directly on important system folders.

## Tests, linting, and tooling

There are currently no test, lint, or formatting commands defined in this repository (no config files or scripts are present beyond `README.md`).

If future contributors introduce tools such as `pytest`, `ruff`, `black`, or packaging/CLI frameworks, they should:
- Add the relevant configuration and scripts (e.g., in `pyproject.toml` or a dedicated `tests/` directory).
- Update this `AGENTS.md` with the exact commands to run tests, lint, and other common development tasks.
