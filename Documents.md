# DatasetLens 🔍

**Open-source dataset inspection and quality analysis toolkit for Machine Learning datasets.**

DatasetLens helps developers and researchers understand their datasets before model training through metadata extraction, format validation, and statistical inspection.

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

Encoding detection includes:

* UTF-8
* UTF-16
* ASCII
* Latin-1

Other encodings may also be detected through `charset-normalizer`.

#### Language Detection

* English
* French
* Spanish
* Other languages supported by `langdetect`

#### Text Analysis Capabilities

* Single file inspection
* Directory inspection
* Metadata generation
* Format detection and distribution analysis
* Supported format validation
* Unsupported format detection
* Encoding detection and distribution analysis
* Language detection and distribution analysis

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
* Image format detection and statistics
* Corrupt image detection
* Supported format validation
* Unsupported format detection

#### Limitations

The Image Inspector focuses on standard image inspection.

Advanced TIFF structures are handled separately by the dedicated TIFF Inspector.

---

### 3. TIFF Inspection and Analysis

The dedicated `TiffInspector` provides inspection capabilities for TIFF datasets, including multipage files and TIFF orientation metadata.

#### Supported Formats

* `.tif`
* `.tiff`

#### TIFF Analysis Capabilities

* Single file inspection
* Directory inspection
* TIFF format validation
* Corrupt TIFF detection
* Unsupported file detection
* Single-page TIFF identification
* Multipage TIFF detection
* Page count analysis
* Page shape inspection
* TIFF orientation metadata inspection
* Rotation and orientation information
* Detection of inconsistent page dimensions

#### 2D and 3D Inspection

DatasetLens distinguishes between:

**Single-page TIFF**
* Identified as a 2D image
* Reports image dimensions
* Reports available orientation metadata

**Multipage TIFF**
* Identifies potential 3D image stacks
* Reports page counts
* Inspects individual page shapes
* Reports available orientation metadata

**Important:** Not every multipage TIFF represents a 3D volume. Multipage documents and scientific image stacks may have different meanings.

#### Inconsistent Page Dimensions

Some TIFF datasets contain pages with different dimensions.

When this occurs:

* Individual page shapes are reported.
* The combined volume shape is left empty.
* The file is not assumed to form a uniform 3D volume.

This prevents misleading volume dimension reporting.

#### Current Limitations

Advanced scientific TIFF interpretation remains under development.

Future improvements may include:

* OME-TIFF metadata interpretation
* Multichannel scientific TIFF support
* Voxel spacing analysis
* Advanced 3D volume validation
* BigTIFF-specific inspection

---

## Project Status

DatasetLens is currently in **Alpha Development**.

### Previous Releases

* **v0.1.0-alpha**
  * Initial experimental release
  * Deleted due to crashes

* **v0.2.0-alphs**
  * Stable Text Inspector build
  * Text inspection and analysis
  * Historical release typo preserved. Typo error must not die! 💀

### Current Release

* **v0.3.0-alpha**
  * Added Image Inspection

### Development Since Current Release

* Added dedicated TIFF Inspector
* Added multipage TIFF inspection
* Added page shape analysis
* Added orientation metadata inspection

These TIFF improvements are under development and are not yet part of the listed current release.

---

## Current Focus

### 1. Dataset Inspection

* Metadata extraction
* Format validation
* File integrity inspection
* Dataset-level statistics
* Distribution-based reporting

### 2. Stability and Performance

* Reduce RAM consumption
* Prevent memory crashes on large datasets
* Avoid excessive terminal output
* Improve large-file processing
* Maintain modular architecture

---

## Next Goals

### 1. Advanced Text Inspector

* Mixed Encoding Detection
* Mixed Language Detection
* Duplicate Detection

### 2. Advanced Image Inspector

* Resolution Analysis
* Aspect Ratio Analysis
* Duplicate Detection

### 3. Advanced TIFF Inspector

* Scientific TIFF metadata support
* Advanced multipage analysis
* Volume structure validation
* Additional TIFF variant support

---

## Future Inspectors

* Volume Inspector
* Graph Inspector
* Audio Inspector
* Video Inspector
* NLP Inspector

---

## Contributors

DatasetLens welcomes community contributions.

See [`CONTRIBUTORS.md`](CONTRIBUTORS.md) for project contributors and acknowledgements.

---
