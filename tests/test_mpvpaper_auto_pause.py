# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2023-2026 Roman Anufriev and Waypaper contributors

import subprocess
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

from waypaper import changer
from waypaper.config import Config


def mpvpaper_command(auto_pause, auto_mode=""):
    """Return the command change_with_mpvpaper starts when no mpvpaper is running."""
    cf = SimpleNamespace(
        fill_option="fill",
        mpvpaper_sound=False,
        mpvpaper_options="",
        mpvpaper_auto_pause=auto_pause,
        mpvpaper_auto_mode=auto_mode,
        color="#ffffff",
    )
    not_running = subprocess.CalledProcessError(1, "pgrep")
    with patch("waypaper.changer.subprocess.check_output", side_effect=not_running), \
            patch("waypaper.changer.subprocess.Popen") as popen:
        changer.change_with_mpvpaper(Path("/tmp/video.mp4"), cf, "eDP-1")
    return popen.call_args.args[0]


class MpvpaperAutoPauseCommandTests(unittest.TestCase):
    def test_no_flags_when_disabled(self):
        command = mpvpaper_command(False, "FULL")
        self.assertNotIn("--auto-pause", command)
        self.assertNotIn("--auto-mode", command)

    def test_auto_pause_flag(self):
        command = mpvpaper_command(True)
        self.assertEqual(command[:3], ["mpvpaper", "--fork", "--auto-pause"])
        self.assertNotIn("--auto-mode", command)

    def test_auto_pause_with_auto_mode(self):
        command = mpvpaper_command(True, "FULL")
        self.assertEqual(
            command[:5], ["mpvpaper", "--fork", "--auto-pause", "--auto-mode", "FULL"]
        )


class MpvpaperAutoPauseMenuTests(unittest.TestCase):
    def select(self, active, auto_pause, auto_mode):
        from waypaper.app import App

        window = SimpleNamespace(
            cf=SimpleNamespace(
                mpvpaper_auto_pause=False, mpvpaper_auto_mode="", save=MagicMock()
            )
        )
        item = MagicMock()
        item.get_active.return_value = active
        App.on_mpv_auto_pause_selected(window, item, auto_pause, auto_mode)
        return window.cf

    def test_selecting_a_mode_saves_it(self):
        cf = self.select(True, True, "FULL")
        self.assertTrue(cf.mpvpaper_auto_pause)
        self.assertEqual(cf.mpvpaper_auto_mode, "FULL")
        cf.save.assert_called_once()

    def test_deselected_item_is_ignored(self):
        cf = self.select(False, True, "MAX")
        self.assertFalse(cf.mpvpaper_auto_pause)
        cf.save.assert_not_called()


class MpvpaperAutoModeConfigTests(unittest.TestCase):
    def read_auto_mode(self, value):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.ini"
            path.write_text(f"[Settings]\nmpvpaper_auto_mode = {value}\n")
            cf = Config()
            cf.config_file = path
            cf.read()
            return cf.mpvpaper_auto_mode

    def test_auto_mode_is_normalized(self):
        self.assertEqual(self.read_auto_mode("full"), "FULL")
        self.assertEqual(self.read_auto_mode("MAX"), "MAX")

    def test_invalid_auto_mode_is_ignored(self):
        self.assertEqual(self.read_auto_mode("sometimes"), "")


if __name__ == "__main__":
    unittest.main()
