# test_repository_holds_no_owner_values.py
#
# SPDX-FileCopyrightText: Copyright (c) 2026, Jared W. Cook
# SPDX-License-Identifier: AGPL-3.0-or-later
"""This repository's own files hold no folder of a computer and no co-author's mail address (card 1315)."""

import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RECORDED = ("README.md", "docs/cookiecutter_input.json", "docs/jekyll/docs/cookiecutter_input.json")
TRAILER = re.compile(r"(?im)^co-authored-by:.*@.*$")


def test_no_home_folder_in_the_readme_or_the_recorded_answers() -> None:
    found = [name for name in RECORDED if re.search(r"/(home|Users)/[a-z]", (ROOT / name).read_text("utf-8"))]
    assert found == []


def test_no_mail_address_of_a_co_author_in_the_changelogs() -> None:
    found = [path.name for path in (ROOT / "changelogs").rglob("*.md") if TRAILER.search(path.read_text("utf-8"))]
    assert found == []


def test_the_changelog_tool_drops_co_author_lines() -> None:
    message = "feat: a thing\n\nWhy.\n\nCo-authored-by: Robin Example <robin@customer.example>\n"
    for rule in tomllib.loads((ROOT / "cliff.toml").read_text("utf-8"))["git"]["commit_preprocessors"]:
        message = re.sub(rule["pattern"], rule["replace"], message)
    assert not TRAILER.search(message) and message.startswith("feat: a thing")
