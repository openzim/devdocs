import argparse
from pathlib import Path
from unittest.mock import patch

import pytest

from devdocs2zim import entrypoint
from devdocs2zim.entrypoint import main, zim_defaults
from devdocs2zim.generator import ZimConfig


def test_zim_defaults_validity():
    parser = argparse.ArgumentParser()
    ZimConfig.add_flags(parser, zim_defaults())

    # Assert parsing the defaults doesn't raise an error.
    ZimConfig.of(parser.parse_args([]))


def test_entrypoint_zimui_dist_default(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.delenv("DEVDOCS_ZIMUI_DIST", raising=False)
    monkeypatch.setattr("sys.argv", ["devdocs2zim", "--all"])
    with patch("devdocs2zim.entrypoint.Generator") as mock_generator:
        main()
        assert mock_generator.call_args.kwargs["zimui_dist"] == str(
            Path(entrypoint.__file__).parent / "zimui"
        )


def test_entrypoint_zimui_dist_env(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("DEVDOCS_ZIMUI_DIST", "/custom/zimui")
    monkeypatch.setattr("sys.argv", ["devdocs2zim", "--all"])
    with patch("devdocs2zim.entrypoint.Generator") as mock_generator:
        main()
        assert mock_generator.call_args.kwargs["zimui_dist"] == "/custom/zimui"
