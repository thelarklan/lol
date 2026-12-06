from __future__ import annotations

import configparser
from pathlib import Path


def test_systemd_controller_unit_template_is_valid() -> None:
    repo_root = Path(__file__).parents[1]
    unit_path = repo_root / "contrib" / "systemd" / "lol-controller@.service"
    docs_path = repo_root / "contrib" / "systemd" / "README.md"

    assert unit_path.is_file()
    assert docs_path.is_file()
    assert "lol-controller@.service" in docs_path.read_text(encoding="utf-8")

    parser = configparser.ConfigParser(interpolation=None)
    parser.optionxform = str  # type: ignore[assignment]
    parser.read_string(unit_path.read_text(encoding="utf-8"))

    assert parser.sections() == ["Unit", "Service", "Install"]
    assert parser["Unit"]["Description"] == "LOL local Jenkins controller for /%I"
    assert parser["Unit"]["After"] == "network.target"
    assert parser["Service"]["Type"] == "oneshot"
    assert parser["Service"]["RemainAfterExit"] == "yes"
    assert parser["Service"]["WorkingDirectory"] == "/%I"
    assert parser["Service"]["Environment"] == "PATH=%h/.local/bin:/usr/local/bin:/usr/bin:/bin"
    assert parser["Service"]["ExecStart"] == "%h/.local/bin/lol up"
    assert parser["Service"]["ExecStop"] == "%h/.local/bin/lol down --yes"
    assert parser["Install"]["WantedBy"] == "default.target"
