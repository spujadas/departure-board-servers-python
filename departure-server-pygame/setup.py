"""
Setup for departure server with pygame backend module
"""

import pathlib

from setuptools import setup, find_namespace_packages

# README isn't included in source distributions
README = pathlib.Path("../README.md")
long_description = README.read_text(encoding="utf-8") if README.exists() else ""

setup(
    name="departure-server-pygame",
    version="2.0.1",
    author="Sébastien Pujadas",
    author_email="sebastien@pujadas.net",
    description="Pygame Departure board back end",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/spujadas/departure-board-servers-python",
    packages=find_namespace_packages(include=["departure.renderer.*"]),
    install_requires=[
        "departure>=2.0.0",
        "pygame",
        "websockets>=11.0.3",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.11',
)
