#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Setup script for TimeTrack-CLI
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README
readme_path = Path(__file__).parent / "README.md"
long_description = readme_path.read_text(encoding='utf-8') if readme_path.exists() else ""

setup(
    name="timetrack-cli",
    version="1.0.0",
    author="TimeTrack Team",
    author_email="",
    description="🕐 Lightweight Terminal Time Tracking & Productivity Analysis Engine",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/gitstq/TimeTrack-CLI",
    py_modules=["timetrack", "exporter"],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Productivity :: Time Tracking",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
    entry_points={
        "console_scripts": [
            "timetrack=timetrack:main",
            "tt=timetrack:main",
        ],
    },
    keywords="time tracking, productivity, cli, terminal, task management",
    project_urls={
        "Bug Reports": "https://github.com/gitstq/TimeTrack-CLI/issues",
        "Source": "https://github.com/gitstq/TimeTrack-CLI",
    },
)
