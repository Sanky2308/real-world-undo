import unittest

from undo import SAMPLE, search


class SearchTests(unittest.TestCase):
    def test_second_screw_ranks_its_observation_first(self):
        matches = search(SAMPLE, "Where did I put the second screw?")
        self.assertEqual(matches[0]["seconds"], 38)

    def test_unseen_object_returns_no_evidence(self):
        self.assertEqual(search(SAMPLE, "Where is the hammer?"), [])

    def test_stopwords_alone_do_not_return_results(self):
        self.assertEqual(search(SAMPLE, "Where is it?"), [])


if __name__ == "__main__":
    unittest.main()
