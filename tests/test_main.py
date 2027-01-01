import unittest
from datetime import date

from app.main import _refresh_completed_months


class FakeClient:
    def __init__(self):
        self.calls = []

    def monthly_energy(self, start_date, end_date):
        self.calls.append((start_date, end_date))
        return {"values": []}


class FakeStore:
    def append(self, record):
        raise AssertionError("No records should be appended")


class RefreshCompletedMonthsTests(unittest.TestCase):
    def test_january_first_skips_empty_year_to_date_range(self):
        client = FakeClient()

        result = _refresh_completed_months(client, FakeStore(), date(2027, 1, 1))

        self.assertEqual(result, [])
        self.assertEqual(client.calls, [])


if __name__ == "__main__":
    unittest.main()
