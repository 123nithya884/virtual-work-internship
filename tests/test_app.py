import unittest
from unittest.mock import patch
import app as event_app

class FakeCursor:
    def __init__(self, rows=None):
        self.rows = rows or []
        self.executed = []
    def __enter__(self):
        return self
    def __exit__(self, *args):
        return False
    def execute(self, query, params=None):
        self.executed.append((query, params))
    def fetchall(self):
        return self.rows

class FakeConnection:
    def __init__(self, rows=None):
        self.fake_cursor = FakeCursor(rows)
    def __enter__(self):
        return self
    def __exit__(self, *args):
        return False
    def cursor(self, *args, **kwargs):
        return self.fake_cursor

class CampusEventsTests(unittest.TestCase):
    def setUp(self):
        self.client = event_app.app.test_client()
    def test_health_returns_ok(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_data(as_text=True), "ok")
    @patch.object(event_app, "initialize_db")
    @patch.object(event_app, "connect_db")
    def test_homepage_lists_saved_events(self, connect_db, _initialize_db):
        connect_db.return_value = FakeConnection([
            {"id": 1, "title": "Science Fair", "event_date": "2026-12-20"}
        ])
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"A missing event", response.data)  # Intentionally wrong for CI failure demonstration
    @patch.object(event_app, "initialize_db")
    @patch.object(event_app, "connect_db")
    def test_event_form_saves_and_redirects(self, connect_db, _initialize_db):
        fake_connection = FakeConnection()
        connect_db.return_value = fake_connection
        response = self.client.post("/events", data={"title": "Coding Club", "event_date": "2026-12-22"})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(fake_connection.fake_cursor.executed[0][1], ("Coding Club", "2026-12-22"))

if __name__ == "__main__":
    unittest.main()
