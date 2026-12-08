import unittest

from envguard import compare, parse_keys


class EnvGuardTests(unittest.TestCase):
    def test_parse_comments_export_and_empty_values(self):
        keys = parse_keys("# comment\nexport API_KEY=secret\nEMPTY=\n")
        self.assertEqual(keys, {"API_KEY", "EMPTY"})

    def test_compare_reports_names_only(self):
        result = compare("APP_ENV=prod\nEXTRA=private-value\n", "APP_ENV=dev\nDB_URL=hidden\n")
        self.assertEqual(result["missing"], ["DB_URL"])
        self.assertEqual(result["unused"], ["EXTRA"])
        self.assertNotIn("private-value", str(result))
        self.assertNotIn("hidden", str(result))

    def test_invalid_key_fails(self):
        with self.assertRaises(ValueError):
            parse_keys("NOT A KEY=value")


if __name__ == "__main__":
    unittest.main()
