import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

from meta_video import MODEL, analyze


class MetaVideoTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.video = Path(self.temp.name) / "clip.mp4"
        self.video.write_bytes(b"test")
        self.client = Mock()
        self.client.files.create.return_value = SimpleNamespace(id="file-example")
        self.client.responses.create.return_value = SimpleNamespace(output_text="In the drawer.")

    def test_question_references_uploaded_file_and_cleans_up(self):
        self.assertEqual(analyze(self.client, self.video, "Where is the cable?"), "In the drawer.")
        request = self.client.responses.create.call_args.kwargs
        self.assertEqual(request["model"], MODEL)
        self.assertEqual(request["input"][0]["content"][1]["file_id"], "file-example")
        self.client.files.delete.assert_called_once_with("file-example")

    def test_upload_is_deleted_when_inference_fails(self):
        self.client.responses.create.side_effect = RuntimeError("request failed")
        with self.assertRaises(RuntimeError):
            analyze(self.client, self.video, "Where is it?")
        self.client.files.delete.assert_called_once_with("file-example")


if __name__ == "__main__":
    unittest.main()
