# test_no_owner_values.py for sphinx-cookiecutter
#
# SPDX-FileCopyrightText: Copyright (c) 2026, Jared W. Cook
# SPDX-License-Identifier: AGPL-3.0-or-later
"""A generated project names the person who made it, never the owner of this template.

The owner's values are not written here: a list of them would publish them again. They are read from
docs/cookiecutter_input.json, the recorded answers this repository itself was made with.
"""

import json
from pathlib import Path

import pytest
from cookiecutter.main import cookiecutter

ROOT = Path(__file__).resolve().parents[1]
RECORD = "docs/cookiecutter_input.json"
PERSONAL = (
    "author",
    "email",
    "github_username",
    "linkedin_usercode",
    "buymeacoffee_username",
    "ga_tracking",
)
CUSTOMER = {"author": "Robin Example"}
# Where a generated project names the person who made it.
CONTACTS = ("conf.py",)
# Everything a project is made from.
HANDED_ON = (
    "cookiecutter.json",
    "hooks",
    ".cookiecutter_includes",
    "{{ cookiecutter.project_slug }}",
    "tests",
)
# The licence keeps the author's copyright notice in copied source files.
NOTICE = "spdx-filecopyrighttext: copyright (c) "
# The approved licence text gives its licensor's contact address, and only that is allowed there.
LICENSOR = "source-code-commercial-1.0.j2"


def owner_values() -> tuple[str, set[str]]:
    """The owner's name, and every value that must not reach anybody else's project."""
    answers = json.loads((ROOT / RECORD).read_text())
    values = {str(answers[key]).casefold() for key in PERSONAL}
    if "+" in answers["email"]:  # a personal mailbox; a role address such as contact@ names nobody
        values.add(answers["email"].casefold().split("+")[0])
    # The account name without its digits is the user name in the owner's home folder.
    values.add(answers["github_username"].casefold().rstrip("0123456789"))
    assert all(len(value) > 4 for value in values), "a recorded answer is missing"
    return answers["author"].casefold(), values


def leaks(*roots: Path) -> list[str]:
    """Name every line, and every file name, that holds one of the owner's values."""
    author, values = owner_values()
    contact = json.loads((ROOT / RECORD).read_text())["email"].casefold()
    found = []
    for root in roots:
        for path in [root, *sorted(root.rglob("*"))]:
            name = str(path.relative_to(root.parent))
            if ".git" in path.parts or "__pycache__" in path.parts:
                continue
            if ".egg-info" in name:
                continue  # Written beside the hooks when this repository is installed.
            if any(value in name.casefold() for value in values):
                found.append(name)
            if not path.is_file():
                continue
            # Where this repository lies on the disk, and where a project was made, is the
            # tester's own business: pytest names its temporary folder after the user.
            text = path.read_text(encoding="utf-8", errors="replace")
            text = text.replace(str(ROOT), "").replace(str(root.parent), "").casefold()
            for number, line in enumerate(text.splitlines(), 1):
                kept = line.replace(author, "") if NOTICE in line else line
                if path.name == LICENSOR:
                    kept = kept.replace(f"<{contact}>", "")
                if any(value in kept for value in values):
                    found.append(f"{name}:{number}")
    return found


def bake(output: Path, answers: dict[str, str]) -> Path:
    """Make a project without external setup; questions left out get the template's defaults."""
    with pytest.MonkeyPatch.context() as patch:
        patch.setenv("CI", "true")
        return Path(
            cookiecutter(
                str(ROOT),
                no_input=True,
                default_config=True,
                output_dir=str(output),
                extra_context=answers,
            )
        )


def test_project_names_its_own_maker(tmp_path: Path) -> None:
    """The project names its maker, and nothing else in the project is the owner's."""
    project = bake(tmp_path, CUSTOMER)
    for name in CONTACTS:
        assert CUSTOMER["author"] in (project / name).read_text(), name
    assert leaks(project) == []


def test_default_answers_are_neutral(tmp_path: Path) -> None:
    """Who presses Enter at every question gets example values."""
    assert leaks(bake(tmp_path, {})) == []


def test_the_folder_a_project_is_made_in_does_not_count(tmp_path: Path) -> None:
    """On the owner's own computer the temporary folder holds the owner's user name."""
    answers = json.loads((ROOT / RECORD).read_text())
    user = answers["github_username"].rstrip("0123456789")
    folder = tmp_path / f"pytest-of-{user}"
    folder.mkdir()
    project = bake(folder, CUSTOMER)
    assert str(folder) not in (project / "docs/cookiecutter_input.json").read_text()
    assert leaks(project) == []


def test_nothing_handed_on_names_the_owner() -> None:
    """Also what one bake does not reach: all includes, hooks, defaults and tests of the template."""
    assert leaks(*(ROOT / name for name in HANDED_ON)) == []


def test_the_check_finds_the_owner() -> None:
    """The check is not empty: this repository's own package data names its owner."""
    assert leaks(ROOT / "pyproject.toml")
