# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2023-2026 Roman Anufriev and Waypaper contributors

import setuptools

# Package metadata (name, version, license, dependencies, entry points) is in pyproject.toml.
setuptools.setup(
    packages=["waypaper"],
    package_data={
        'waypaper': ['data/waypaper.desktop', 'data/waypaper.svg']
    },
    include_package_data=True,
    data_files=[
        ('share/icons/hicolor/scalable/apps',
         ['data/waypaper.svg']
         ),
        ('share/applications',
         ['data/waypaper.desktop']
         ),
        ('share/man/man1',
         ['data/waypaper.1.gz']
         ),
        ('share/systemd/user',
         ['data/waypaperd.service']
         ),
    ],
)
