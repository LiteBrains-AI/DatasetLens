# DatasetLens 🔍

**Open-source dataset inspection and quality analysis toolkit for Machine Learning datasets.**

---

## Current Features

### 1. Text Inspection and Analysis

#### Supported Formats

* `.txt`
* `.csv`
* `.json`
* `.jsonl`
* `.xml`
* `.md`
* `.tsv`
* `.yaml`
* `.yml`

#### Supported Encodings

* UTF-8
* UTF-16
* ASCII
* Latin-1

#### Language Detection

* English
* French
* Spanish

 And more

#### Text Analysis Capabilities

* Single file inspection
* Directory inspection
* Metadata generation
* Format detection & distribution analysis
* Supported format validation
* Unsupported format detection
* Encoding detection& distribution analysis
* Language detection & distribution analysis

---

### 2. Image Inspection and Analysis

#### Supported Formats

* `.jpg`
* `.jpeg`
* `.png`
* `.bmp`
* `.webp`
* `.tiff`

#### Image Analysis Capabilities

* Single file inspection
* Directory inspection
* Image format detection & statistics
* Corrupt image detection
* Supported format validation
* Unsupported format detection

### 3. TIFF Inspection

The dedicated `TiffInspector` supports `.tif` and `.tiff` files in a single
file or directory. It reports corrupt and unsupported files, detects
multipage TIFFs as 3D stacks, distinguishes them from single-page 2D images,
and summarizes page shapes and TIFF orientation/rotation metadata. For
multipage TIFFs with differently sized pages, the per-page shapes are reported
and the combined shape is left empty.

---

## Project Status

### Previous Release

- v0.1.0-alpha (**Deleted**, Due to crashes)
- v0.2.0-alphs (Stable build, Text only) <----- Typo error must not die! 💀

### Current Release

- v0.3.0-alpha (Added Image Inspection)

### Current Focus

1. Normal Inspection
     * Metadata
     * Validation

2. Stability
    * RAM crash


### Next Goals

1. Adv Text Inspector
     - Mixed Encoding Detection
     - Mixed Language Detection
     - Duplicate Detection

2. Adv Image Inspector
     - Resolution Analysis
     - Aspect Ratio Analysis
     - Duplicate Detection

### Future Inspectors

* Volume Inspector
* Graph Inspector
* Audio Inspector
* Video Inspector
* NLP Inspector

---

## Contributors

See [`CONTRIBUTORS.md`](CONTRIBUTORS.md) for project contributors and acknowledgements.
