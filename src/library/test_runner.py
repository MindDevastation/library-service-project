"""Fail closed on network attempts and empty test discovery."""

from unittest.mock import patch

from django.test.runner import DiscoverRunner


def _blocked(*args, **kwargs):
    raise RuntimeError("Outbound networking disabled in the offline test suite")


class OfflineTestRunner(DiscoverRunner):
    def build_suite(self, *args, **kwargs):
        suite = super().build_suite(*args, **kwargs)
        if suite.countTestCases() == 0:
            raise RuntimeError("No tests discovered; refusing a false-green run")
        return suite

    def run_tests(self, *args, **kwargs):
        with (
            patch("socket.socket.connect", _blocked),
            patch("socket.socket.connect_ex", _blocked),
            patch("socket.getaddrinfo", _blocked),
        ):
            return super().run_tests(*args, **kwargs)
