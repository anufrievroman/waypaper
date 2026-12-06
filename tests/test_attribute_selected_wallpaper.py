# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2023-2026 Roman Anufriev and Waypaper contributors

import unittest
from pathlib import Path

from waypaper.config import Config


class AttributeSelectedWallpaperTests(unittest.TestCase):
    def select(self, cf, monitor, wallpaper):
        cf.selected_monitor = monitor
        cf.selected_wallpaper = Path(wallpaper)
        cf.attribute_selected_wallpaper()

    def test_same_monitor_twice_on_fresh_config(self):
        cf = Config()
        self.select(cf, "eDP-1", "/tmp/a.png")
        self.select(cf, "eDP-1", "/tmp/b.png")
        self.assertEqual(cf.monitors, ["eDP-1"])
        self.assertEqual(cf.wallpapers, [Path("/tmp/b.png")])

    def test_monitor_without_wallpaper_is_dropped(self):
        cf = Config()
        cf.monitors = ["All", "eDP-1"]
        cf.wallpapers = [Path("/tmp/a.png")]
        self.select(cf, "eDP-1", "/tmp/b.png")
        self.assertEqual(len(cf.monitors), len(cf.wallpapers))
        self.assertEqual(dict(zip(cf.monitors, cf.wallpapers))["eDP-1"], Path("/tmp/b.png"))

    def test_two_monitors_keep_their_wallpapers(self):
        cf = Config()
        self.select(cf, "DP-1", "/tmp/a.png")
        self.select(cf, "HDMI-A-1", "/tmp/b.png")
        self.select(cf, "DP-1", "/tmp/c.png")
        self.assertEqual(cf.monitors, ["DP-1", "HDMI-A-1"])
        self.assertEqual(cf.wallpapers, [Path("/tmp/c.png"), Path("/tmp/b.png")])


if __name__ == "__main__":
    unittest.main()
