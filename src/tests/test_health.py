import socket
from unittest import TestSuite
from unittest.mock import patch

from django.conf import settings
from django.test import SimpleTestCase
from django.test.runner import DiscoverRunner

from library.test_runner import OfflineTestRunner


class PortfolioHealthTests(SimpleTestCase):
    def test_health_is_public_and_does_not_use_database(self):
        response = self.client.get("/api/health/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_health_rejects_mutations(self):
        self.assertEqual(self.client.post("/api/health/").status_code, 405)

    def test_offline_database_is_isolated(self):
        config = settings.DATABASES["default"]
        self.assertEqual(config["ENGINE"], "django.db.backends.sqlite3")
        self.assertIn(
            config["NAME"],
            (":memory:", "file:memorydb_default?mode=memory&cache=shared"),
        )
        self.assertFalse(config.get("TEST", {}).get("MIRROR"))

    def test_network_guard_blocks_dns(self):
        with self.assertRaisesRegex(RuntimeError, "Outbound networking disabled"):
            socket.getaddrinfo("example.invalid", 443)

    def test_runner_rejects_zero_tests(self):
        with patch.object(DiscoverRunner, "build_suite", return_value=TestSuite()):
            with self.assertRaisesRegex(RuntimeError, "No tests discovered"):
                OfflineTestRunner().build_suite([])
