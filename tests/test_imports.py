"""Check that the research modules can be imported."""

import importlib

import pytest


@pytest.mark.parametrize("module", ["fe_beam", "iesm", "rfm", "metrics"])
def test_module_imports(module: str) -> None:
    importlib.import_module(f"src.{module}")
