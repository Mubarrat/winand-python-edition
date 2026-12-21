import unittest


class EnterpriseNothingTests(unittest.TestCase):
def test_nothing_at_all(self):
self.assertIsNone(None)


if __name__ == "__main__":
unittest.main()