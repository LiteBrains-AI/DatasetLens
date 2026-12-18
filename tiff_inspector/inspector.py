from pathlib import Path

from PIL import Image


class TiffInspector:
    SUPPORTED_EXTENSIONS = {".tif", ".tiff"}
    ORIENTATION_ROTATIONS = {
        1: 0,
        2: 0,
        3: 180,
        4: 0,
        5: 90,
        6: 90,
        7: 270,
        8: 270,
    }

    def __init__(self, dataset_path: str):
        self.dataset_path = Path(dataset_path)

        if not self.dataset_path.exists():
            raise FileNotFoundError(
                f"Path does not exist: {dataset_path}"
            )

    def inspect(self):
        files = (
            [self.dataset_path]
            if self.dataset_path.is_file()
            else sorted(
                path
                for path in self.dataset_path.rglob("*")
                if path.is_file()
            )
        )
        tiff_files = [
            path
            for path in files
            if path.suffix.lower() in self.SUPPORTED_EXTENSIONS
        ]

        valid_tiffs = []
        corrupt_files = 0

        for path in tiff_files:
            try:
                valid_tiffs.append(self._inspect_file(path))
            except (OSError, ValueError, SyntaxError):
                corrupt_files += 1

        dimensionality_distribution = {"2D": 0, "3D": 0}
        rotation_distribution = {}
        shape_distribution = {}
        multipage_tiffs = 0

        for tiff in valid_tiffs:
            dimensionality_distribution[tiff["dimensionality"]] += 1
            multipage_tiffs += tiff["is_multipage"]
            rotation = str(tiff["rotation_degrees"])
            rotation_distribution[rotation] = (
                rotation_distribution.get(rotation, 0) + 1
            )
            shape = (
                str(tuple(tiff["shape"]))
                if tiff["shape"] is not None
                else "variable"
            )
            shape_distribution[shape] = (
                shape_distribution.get(shape, 0) + 1
            )

        results = {
            "total_files": len(files),
            "valid_tiffs": len(valid_tiffs),
            "corrupt_files": corrupt_files,
            "unsupported_files": len(files) - len(tiff_files),
            "multipage_tiffs": multipage_tiffs,
            "dimensionality_distribution": dimensionality_distribution,
            "rotation_distribution_degrees": rotation_distribution,
            "shape_distribution": shape_distribution,
            "files": valid_tiffs,
        }

        print("=== TIFF Inspection Report ===")
        for key, value in results.items():
            if key != "files":
                print(f"{key}: {value}")

        return results

    @classmethod
    def _inspect_file(cls, path: Path):
        with Image.open(path) as image:
            page_count = getattr(image, "n_frames", 1)
            page_shapes = []
            orientations = []
            rotations = []

            for page_index in range(page_count):
                image.seek(page_index)
                width = image.tag_v2.get(256, image.width)
                height = image.tag_v2.get(257, image.height)
                channels = len(image.getbands())
                page_shape = [height, width]
                if channels > 1:
                    page_shape.append(channels)
                page_shapes.append(page_shape)

                orientation = image.tag_v2.get(274, 1)
                if isinstance(orientation, tuple):
                    orientation = orientation[0]
                orientation = int(orientation)
                orientations.append(orientation)
                rotations.append(
                    cls.ORIENTATION_ROTATIONS.get(orientation, 0)
                )

            consistent_shapes = all(
                shape == page_shapes[0]
                for shape in page_shapes
            )
            shape = list(page_shapes[0])
            if page_count > 1 and consistent_shapes:
                shape.insert(0, page_count)
            elif not consistent_shapes:
                shape = None

        return {
            "file": str(path),
            "shape": shape,
            "page_shapes": page_shapes,
            "page_count": page_count,
            "is_multipage": page_count > 1,
            "dimensionality": "3D" if page_count > 1 else "2D",
            "orientations": orientations,
            "rotation_degrees": rotations[0],
            "rotations_degrees": rotations,
        }
