import re
from pathlib import Path

import yaml


def test_search_separates_adjacent_terms_but_keeps_compound_names():
    # Read the config without importing Material's custom YAML tags.
    config = Path(__file__).resolve().parents[1] / "mkdocs.yml"
    plugins = yaml.load(config.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)["plugins"]
    search = next((p["search"] for p in plugins if isinstance(p, dict) and "search" in p), {})
    separator = re.compile(search.get("separator", r"[\s\-]+"))

    text = "ALB/NLB PV/PVC (ConfigMaps,PV,PVCs) EC2,RDS CI/CD ci/cd Node.js"
    assert separator.split(text) == [
        "ALB", "NLB", "PV", "PVC", "ConfigMaps", "PV", "PVCs", "EC2", "RDS",
        "CI/CD", "ci/cd", "Node.js",
    ]
