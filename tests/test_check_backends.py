# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2023-2026 Roman Anufriev and Waypaper contributors

import unittest
from types import SimpleNamespace
from unittest.mock import Mock

from waypaper.app import App


class CheckBackendsTests(unittest.TestCase):
    def check(self, installed_backends, backend, post_command):
        app = SimpleNamespace(
            cf=SimpleNamespace(installed_backends=installed_backends, backend=backend, post_command=post_command),
            txt=SimpleNamespace(err_backend="no backend"),
            show_message=Mock(),
        )
        App.check_backends(app)

    def test_custom_command_does_not_need_a_backend(self):
        self.check(["none"], "none", "my-command $wallpaper")

    def test_no_backend_and_no_command_shows_the_error(self):
        with self.assertRaises(SystemExit):
            self.check(["none"], "none", "")

    def test_missing_backend_shows_the_error(self):
        with self.assertRaises(SystemExit):
            self.check(["none"], "swaybg", "my-command $wallpaper")

    def test_installed_backend(self):
        self.check(["none", "swaybg"], "swaybg", "")


if __name__ == "__main__":
    unittest.main()
