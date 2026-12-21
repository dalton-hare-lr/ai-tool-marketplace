import re
import unittest
from html.parser import HTMLParser
from pathlib import Path


class TimelineParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.points = []
        self.paths = {}
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "a" and "timeline-point" in attrs.get("class", "").split():
            self.points.append(attrs)
        if tag == "path" and attrs.get("class", "").startswith("timeline-line-"):
            self.paths[attrs["class"]] = attrs["d"]


class WorkflowPageTests(unittest.TestCase):
    def test_branches_merge_into_one_shared_timeline(self):
        parser = TimelineParser()
        parser.feed((Path(__file__).resolve().parents[1] / "site/workflows.html").read_text())

        for branch in ("create", "import"):
            self.assertEqual(
                [int(point["data-step"]) for point in parser.points if point.get("data-branch") == branch],
                [1, 2, 3],
            )
        self.assertEqual(
            [int(point["data-step"]) for point in parser.points if "data-branch" not in point],
            [4, 5, 6],
        )
        for point in parser.points:
            self.assertIn(point["href"].removeprefix("#"), parser.ids)

        def coordinates(path):
            return re.findall(r"\d+(?:\.\d+)?", path)

        shared_start = coordinates(parser.paths["timeline-line-shared"])[:2]
        for branch in ("create", "import"):
            self.assertEqual(coordinates(parser.paths[f"timeline-line-{branch}"])[-2:], shared_start)


if __name__ == "__main__":
    unittest.main()
