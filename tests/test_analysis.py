import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from shutil import copytree

from src.analyze import DATA, analyze, load


class CitationTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = copytree(DATA, Path(tmp.name) / "input")

    def test_duplicates_and_shared_prompts(self):
        result = analyze(*load(self.folder))
        row = result["summary"].iloc[0]
        self.assertEqual((row.citations, row.unique_urls, row.citing_responses,
                          row.citing_prompts), (5, 3, 4, 3))
        self.assertEqual((row.top1, row.top3, row.top10), (.4, 1, 1))
        self.assertAlmostEqual(row.hhi, .36)
        self.assertEqual(result["urls"]["count"].tolist(), [2, 2, 1])

    def test_two_brands_and_blank_answer_labels(self):
        result = analyze(*load(self.folder))
        self.assertEqual(result["summary"].visibility.tolist(), [.5, .5])
        self.assertEqual(result["monthly"].mentions.tolist(), [1, 2, 2, 1])
        self.assertEqual(result["monthly"].responses.tolist(), [3]*4)

    def test_owned_without_mention(self):
        result = analyze(*load(self.folder))
        self.assertEqual(result["summary"].set_index("brand").owned_share.to_dict(),
                         {"Veylo": .4, "Orvani": .2})
        self.assertEqual(result["domains"].set_index("citation_domain").loc[
            "review.example", "prompts"], 1)

    def test_no_links(self):
        path = self.folder / "citations.csv"
        path.write_text(path.read_text().splitlines()[0] + "\n")
        report = analyze(*load(self.folder))["summary"]
        self.assertEqual(report.citations.sum(), 0)
        self.assertTrue(report[["owned_share", "hhi", "top1"]].isna().all().all())
        self.assertEqual(report.responses.tolist(), [6, 6])

    def test_bad_labels(self):
        path = self.folder / "mentions.csv"
        original = path.read_text()
        for replacement in ["R1,Veylo,\n", "", "R1,Veylo,1\n"*2]:
            with self.subTest(replacement=replacement):
                path.write_text(original.replace("R1,Veylo,1\n", replacement))
                with self.assertRaises(ValueError):
                    load(self.folder)

    def test_domain_mismatch(self):
        path = self.folder / "citations.csv"
        path.write_text(path.read_text().replace(",veylo.example", ",other.example"))
        with self.assertRaises(ValueError):
            load(self.folder)
