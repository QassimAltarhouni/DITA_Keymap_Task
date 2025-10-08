# DITA Keymap Generator

A command-line Python tool to generate DITA keymap files from DITA reference topics by extracting `<keyword id="...">text</keyword>` elements.

---

## Table of Contents

- [Introduction](#introduction)
- [Features](#features)
- [Usage](#usage)
- [Configuration](#configuration)
- [Examples](#examples)
- [Dependencies](#dependencies)
- [Troubleshooting](#troubleshooting)

---

## Introduction

The DITA Keymap Generator automates the creation of DITA keymap files by parsing an input DITA reference XML file. It extracts keyword identifiers and their corresponding text, then generates a properly structured and optionally cleaned `.ditamap` output.

---

## Features

- Extracts keywords from DITA XML files.
- Generates well-formatted DITA keymaps.
- Supports output customization.
- Cleans raw keymap files for final use.
- CLI interface with helpful argument parsing.

---

## Usage

```bash
python main.py <input_xml> [output_xml] [--out-dir OUTPUT_DIR]
```

### Arguments

- `input_xml`: Path to the DITA reference XML file.
- `output_xml` (optional): Desired output file path.
- `--out-dir OUTPUT_DIR` (optional): Directory where the output is saved (default is `output/`).

### Example

```bash
python main.py input/r_standards.xml
```

This generates a raw and cleaned `.ditamap` file inside the `output/` directory.

---

## Configuration

The script uses the following default settings:

- Default Output Directory: `output/`
- Output File Name: Based on the input file's stem + `_keymap.ditamap`

You can override the output file or directory using CLI options.

---

## Examples

```bash
# Basic usage
python main.py input/my_topic.xml

# Specify output file
python main.py input/my_topic.xml output/my_map.ditamap

# Change output directory
python main.py input/my_topic.xml --out-dir build/
```

---

## Dependencies

Minimum required Python version: Python 3.10+

Python modules used:

- `argparse`
- `pathlib`
- `sys`
- Custom modules in the `keymap/` directory (e.g., `parser`, `builder`, `writer`)

> Ensure the `keymap/` directory is present in your project structure. If needed, create a `requirements.txt`.

---

## Troubleshooting

- No `<keyword>` elements found:
  - Ensure your input XML contains valid `<keyword id="...">text</keyword>` elements.
  - Validate XML structure.

- Permission errors or missing output:
  - Check write permissions on the output directory.
  - Use absolute paths to avoid confusion.
