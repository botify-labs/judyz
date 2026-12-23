# judyz

Python wrapper for the [Judy](https://judy.sourceforge.net/) library, using
[CFFI](https://cffi.readthedocs.io/).

## Installation

judyz loads libJudy at runtime. On Debian and Ubuntu:

    apt install libjudydebian1
    pip install judyz-cffi

## Development

Install libJudy and [uv](https://docs.astral.sh/uv/), then:

    uv run pytest
    uv run prek run --all-files

To release a new version, publish a GitHub release with a `vX.Y.Z` tag: CI uploads it to PyPI once
a maintainer approves the deployment.
