import tempfile
import unittest
from pathlib import Path

from PIL import Image, TiffImagePlugin

from tiff_inspector import TiffInspector


class TiffInspectorTests(unittest.TestCase):
    def test_detects_2d_and_rotated_tiff(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "rotated.TIFF"
            image = Image.new("L", (8, 5))
            tags = TiffImagePlugin.ImageFileDirectory_v2()
            tags[274] = 6
            image.save(path, tiffinfo=tags)

            result = TiffInspector(directory).inspect()

        self.assertEqual(result["valid_tiffs"], 1)
        self.assertEqual(result["dimensionality_distribution"]["2D"], 1)
        self.assertEqual(result["files"][0]["shape"], [5, 8])
        self.assertEqual(result["files"][0]["rotation_degrees"], 90)

    def test_detects_multipage_stack_and_unsupported_files(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "stack.tif"
            pages = [
                Image.new("L", (8, 5)),
                Image.new("L", (8, 5)),
                Image.new("L", (8, 5)),
            ]
            pages[0].save(path, save_all=True, append_images=pages[1:])
            (Path(directory) / "notes.txt").write_text("not a TIFF")

            result = TiffInspector(directory).inspect()

        self.assertEqual(result["valid_tiffs"], 1)
        self.assertEqual(result["unsupported_files"], 1)
        self.assertEqual(result["multipage_tiffs"], 1)
        self.assertEqual(result["dimensionality_distribution"]["3D"], 1)
        self.assertEqual(result["files"][0]["shape"], [3, 5, 8])

    def test_counts_corrupt_tiff_without_stopping_inspection(self):
        with tempfile.TemporaryDirectory() as directory:
            (Path(directory) / "broken.tif").write_bytes(b"not a TIFF")

            result = TiffInspector(directory).inspect()

        self.assertEqual(result["valid_tiffs"], 0)
        self.assertEqual(result["corrupt_files"], 1)

    def test_reports_variable_page_shapes(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "variable.tif"
            pages = [
                Image.new("L", (8, 5)),
                Image.new("L", (4, 3)),
            ]
            pages[0].save(path, save_all=True, append_images=pages[1:])

            result = TiffInspector(directory).inspect()

        self.assertIsNone(result["files"][0]["shape"])
        self.assertEqual(
            result["files"][0]["page_shapes"],
            [[5, 8], [3, 4]],
        )
        self.assertEqual(result["shape_distribution"], {"variable": 1})


if __name__ == "__main__":
    unittest.main()
