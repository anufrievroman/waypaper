# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2023-2026 Roman Anufriev and Waypaper contributors

"""Paths and commands with a percent sign must survive saving and reading."""

import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from waypaper.config import Config


class PercentSignTests(unittest.TestCase):

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        names = ("HOME", "XDG_CONFIG_HOME", "XDG_STATE_HOME", "XDG_CACHE_HOME")
        env = patch.dict(os.environ, {name: f"{folder.name}/{name}" for name in names})
        env.start()
        self.addCleanup(env.stop)

    def test_save_and_read(self):
        folders = [Path("/pictures/100% nature")]
        wallpapers = [Path("/pictures/100% nature/50%.png")]
        for use_xdg_state in (False, True):
            with self.subTest(use_xdg_state=use_xdg_state):
                saved = Config()
                saved.use_xdg_state = use_xdg_state
                saved.image_folder_list = folders
                saved.wallpapers = wallpapers
                saved.post_command = "echo $wallpaper >> $(date +%F).log"
                saved.save()

                loaded = Config()
                loaded.read()
                loaded.read_state()
                self.assertEqual(loaded.image_folder_list, folders)
                self.assertEqual(loaded.wallpapers, wallpapers)
                self.assertEqual(loaded.post_command, saved.post_command)


if __name__ == "__main__":
    unittest.main()
