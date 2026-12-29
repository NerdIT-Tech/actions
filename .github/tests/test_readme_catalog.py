"""The catalog in README.md lists every component, and nothing else.

A caller finds components through the catalog, so a component that it omits is
effectively unpublished.
"""

from __future__ import annotations

import re

import pytest

from conftest import REPO_ROOT, composite_actions, relative, reusable_workflows

README = (REPO_ROOT / "README.md").read_text(encoding="utf-8")

#: A catalog row: `| [name](path) | purpose |`.
ROW = re.compile(r"^\| \[(?P<name>[\w-]+)\]\((?P<path>[^)#]+)\) \| (?P<purpose>\S.*) \|$", re.M)
ROWS = [(m["name"], m["path"]) for m in ROW.finditer(README)]
NAMES = [name for name, _ in ROWS]

COMPONENTS = [path.parent.name for path in composite_actions()]
COMPONENTS += [path.stem for path in reusable_workflows()]


def test_there_are_components_to_check():
    """Guard the guard: a broken glob would make the tests below vacuous."""
    assert len(COMPONENTS) >= 40


@pytest.mark.parametrize("component", COMPONENTS)
def test_component_is_listed_once(component):
    assert NAMES.count(component) == 1, (
        f"README.md lists {component} {NAMES.count(component)} times. Add one "
        "row for it to the catalog."
    )


@pytest.mark.parametrize("name,path", ROWS, ids=NAMES)
def test_row_links_to_its_component(name, path):
    target = REPO_ROOT / path
    assert target.is_file(), f"README.md links {name} to {path}, which doesn't exist."
    owner = target.stem if target.suffix == ".yml" and target.name != "action.yml" else target.parent.name
    assert owner == name, f"README.md links {name} to {relative(target)}."
