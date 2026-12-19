import os

import pytest

from ultron.server.ultron_brain import _modules


@pytest.mark.skipif(os.name == "nt", reason="desktop control is supported on Windows")
def test_voice_brain_loads_without_windows_desktop_control():
    modules = _modules()

    assert all(module.__name__ != "ultron.server.desktop_control" for module in modules)
    assert "desktop_click" not in {name for module in modules for name in module.NAMES}
