# DatasetLens 🔍

**Open-source dataset inspection and quality analysis toolkit for Machine Learning datasets.**

> **Know your dataset before you train your model.**

DatasetLens helps ML developers and researchers inspect, validate, and understand their datasets before model training.

---

## 🚀 Introduction

Machine Learning datasets come in many formats, structures, and sizes.

Inspecting them manually can be time-consuming, especially when working with large datasets or unfamiliar file formats.

DatasetLens aims to simplify this process through lightweight, modular inspection tools.

### What Can DatasetLens Inspect?

- File formats and dataset composition
- Supported and unsupported files
- Corrupt or unreadable files
- File metadata
- Text encodings and languages
- Dataset-level distributions
- TIFF page structures and orientation metadata

The goal is simple:

**Inspect first. Understand your data. Train with confidence.**

---

## 📦 Project Status

🚧 **Early Development | Alpha**

DatasetLens is actively evolving. Features and APIs may change between alpha releases.

### Release History

- **v0.1.0-alpha**: Initial experimental build (deleted due to crashes).
- **v0.2.0-alphs**: Stable text-only build. Typo error must not die! 💀
- **v0.3.0-alpha**: Added Image Inspector.

### Current Development

- TIFF inspection support
- Large dataset stability
- Memory efficiency
- Inspection quality improvements
- Additional dataset modalities

> ⭐ **Star this repository to follow development, or open an issue to suggest a feature! 🐱**

---

## 🔍 Current Features

### 1. Text Inspector ✅

Inspect text-based datasets and their metadata.

**Supported formats:**

`.txt` `.csv` `.json` `.jsonl` `.xml` `.md` `.tsv` `.yaml` `.yml`

**Capabilities:**

- Single-file and directory inspection
- Metadata extraction
- Format distribution analysis
- Supported and unsupported file detection
- Encoding detection and distribution analysis
- Language detection and distribution analysis

Uses `charset-normalizer` and `langdetect` for text analysis.

### 2. Image Inspector ✅

Inspect standard image datasets.

**Supported formats:**

`.jpg` `.jpeg` `.png` `.bmp` `.webp` `.tiff`

**Capabilities:**

- Image format identification
- Image format statistics
- Corrupt image detection
- Supported and unsupported file detection
- Directory inspection

### 3. TIFF Inspector ✅

Dedicated inspection for TIFF datasets.

**Supported formats:**

`.tif` `.tiff`

**Capabilities:**

- Single-file and directory inspection
- Single-page TIFF identification
- Multipage TIFF detection
- TIFF page count reporting
- Individual page shape analysis
- Orientation and rotation metadata inspection
- Corrupt and unsupported file detection
- Detection of inconsistent page dimensions

**Important TIFF Note:**

Multipage TIFF files can represent image stacks, but not every multipage TIFF is a 3D volume.

DatasetLens reports available structural information without assuming that every multipage file represents a valid 3D dataset.

Advanced scientific TIFF interpretation remains under development.

---

## 🛠️ Installation

Clone the repository:

```bash
git clone https://github.com/PrinceZaman-2005/DatasetLens.git
cd DatasetLens
```

Install the project dependencies:

```bash
python -m pip install -r requirements.txt
```

---

## 🗺️ Roadmap

### In Development

- [ ] Mixed encoding detection
- [ ] Mixed language detection
- [ ] Duplicate detection
- [ ] Advanced image analysis
- [ ] Advanced TIFF analysis
- [ ] Large dataset performance improvements

### Future Inspectors

- [ ] 3D Volume and Voxel Inspector
- [ ] Point Cloud Inspector
- [ ] Graph Inspector
- [ ] Audio Inspector
- [ ] Video Inspector
- [ ] Advanced NLP Inspector

---

## 📚 Documentation

For additional technical information:

- 📚 [Project Documentation](Documents.md)
- 👥 [Contributors](CONTRIBUTORS.md)

---

## 🤝 Contributing

DatasetLens is an open-source project, and community contributions are welcome!

You can help by:

- Reporting bugs
- Suggesting features
- Improving documentation
- Testing different dataset formats
- Contributing new inspection capabilities

Feel free to open an issue or submit a pull request.

---

## 📄 License

See [LICENSE](LICENSE) for licensing information.

---

**Built for developers and researchers who believe understanding data matters as much as training models.** 🐱
