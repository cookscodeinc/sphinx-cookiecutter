# test_bake_project.py for sphinx-cookiecutter
#
# SPDX-FileCopyrightText: Copyright (c) 2025-2026, Jared W. Cook
# SPDX-License-Identifier: AGPL-3.0-or-later
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as
# published by the Free Software Foundation, either version 3 of the
# License, or (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU Affero General Public License for more details.
#
# You should have received a copy of the GNU Affero General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.


import json
import subprocess
import sys
from pathlib import Path

import pytest
import yaml
from cookiecutter.main import cookiecutter
from pytest_cookies.plugin import Cookies


def test_bake_with_defaults(cookies: Cookies) -> None:
    """Ensure the template bakes correctly with default context."""
    result = cookies.bake()
    assert result.exit_code == 0
    assert result.exception is None
    assert result.project_path.is_dir()

    # Optional sanity checks
    project_name = result.project_path.name
    assert project_name == "sphinx-cookiecutter"
    test_file = result.project_path / "Makefile"
    assert test_file.exists()


def test_bake_with_custom_name(cookies: Cookies) -> None:
    """Ensure custom project_name works."""
    result = cookies.bake(extra_context={"project_name": "Test Project"})
    assert result.exit_code == 0
    assert result.exception is None
    assert result.project_path.is_dir()
    assert result.project_path.name == "test-project"


ROOT = Path(__file__).resolve().parents[1]


def test_relative_source_and_quoted_metadata(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Resolve local source paths and preserve quoted/Unicode Python metadata."""
    monkeypatch.delenv("CI", raising=False)
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    output = tmp_path / "output"
    name = 'Example "Docs"'
    author = r"O'Connor \ Documentation — é"
    subprocess.run(
        [
            sys.executable,
            "-m",
            "cookiecutter",
            ".",
            "--no-input",
            "--output-dir",
            str(output),
            f"project_name={name}",
            f"author={author}",
            "_is_sub_template=False",
        ],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    project = output / "example-docs"
    config = (project / "conf.py").read_text()
    compile(config, str(project / "conf.py"), "exec")
    assert not (home / ".config/nutri-matic").exists()
    assert not (project / "docs/jekyll").exists()
    assert not (project / ".github/workflows/cla.yml").exists()
    assert not (project / ".git").exists()
    context = json.loads((project / "docs/cookiecutter_input.json").read_text())
    assert context["author"] == author


@pytest.mark.parametrize("embedded", [True, False])
def test_actual_sphinx_build(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, embedded: bool
) -> None:
    """Build actual API docs with both output formats, including front matter."""
    monkeypatch.delenv("CI", raising=False)
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    host = tmp_path / "host"
    host.mkdir()
    if embedded:
        # Exercise the parent's exact shared docs hook with a local template.
        monkeypatch.syspath_prepend(str(ROOT / ".cookiecutter_includes/hooks"))
        monkeypatch.chdir(host)
        from post_gen_logic.docs import generate_docs_templates  # noqa: PLC0415

        context = {
            "project_name": "Example Docs",
            "author": "Example Author",
            "version": "1.2.3",
            "add_github_docs": False,
            "add_sphinx_docs": True,
        }
        generate_docs_templates(context, template_sources={"sphinx": str(ROOT)})
        project = host / "docs/sphinx"
        source = host / "src"
        before = (project / "conf.py").read_bytes()
        generate_docs_templates(context, template_sources={"sphinx": str(ROOT)})
        assert (project / "conf.py").read_bytes() == before
    else:
        project = Path(
            cookiecutter(
                str(ROOT),
                no_input=True,
                extra_context={
                    "project_name": "Example Docs",
                    "_is_sub_template": False,
                },
                output_dir=str(host),
            )
        )
        source = project / "src"
    assert not (home / ".config/nutri-matic").exists()
    assert not (project / "docs/jekyll").exists()
    assert not (project / "cla").exists()
    source.mkdir()
    (source / "example.py").write_text(
        '"""Example module."""\n\ndef greeting(name: str) -> str:\n'
        '    """Return a greeting."""\n    return name\n'
    )
    with (project / "api.rst").open("a") as stream:
        stream.write("\n   example\n")
    command = [
        "make",
        f"SPHINXBUILD={sys.executable} -m sphinx",
        "SPHINXOPTS=-W --keep-going",
    ]
    subprocess.run(
        [*command, "html"], cwd=project, check=True, capture_output=True, text=True
    )
    destination = tmp_path / "published docs"
    subprocess.run(
        [*command, "-j2", "all", f"PUBLISHDIR={destination}"],
        cwd=project,
        check=True,
        capture_output=True,
        text=True,
    )
    assert (project / "_build/html/api/example.html").is_file()
    for relative, title, parent in (
        ("api.md", "api", "Example Docs"),
        ("api/example.md", "example", "api"),
    ):
        content = (destination / relative).read_text()
        assert content.startswith("---\n")
        metadata = yaml.safe_load(content.split("---\n", 2)[1])
        assert metadata["title"] == title
        assert metadata["parent"] == parent
        assert metadata["layout"] == "default"
    assert "example.greeting" in (destination / "api/example.md").read_text()
    _assert_safe_publication(command, project, destination, tmp_path)


def _assert_safe_publication(
    command: list[str], project: Path, destination: Path, tmp_path: Path
) -> None:
    """Verify repeated publication and rejection of unrelated destinations."""
    # Repeated publication preserves the build output and generated content.
    expected = (destination / "api.md").read_bytes()
    subprocess.run(
        [*command, "-j2", "all", f"PUBLISHDIR={destination}"],
        cwd=project,
        check=True,
        capture_output=True,
        text=True,
    )
    assert (project / "_build/markdown/api.md").is_file()
    assert (destination / "api.md").read_bytes() == expected
    # Publication cannot replace a directory containing unrelated files.
    unrelated = tmp_path / "unrelated"
    unrelated.mkdir()
    sentinel = unrelated / "keep.txt"
    sentinel.write_text("keep")
    result = subprocess.run(
        [*command, "publish-markdown", f"PUBLISHDIR={unrelated}"],
        cwd=project,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode != 0
    assert "Refusing to replace unrelated publication directory" in result.stderr
    assert sentinel.read_text() == "keep"


def test_lint_targets_render_once(tmp_path: Path) -> None:
    """Run all lint checks from one rendering dependency."""
    result = subprocess.run(
        [
            "make",
            "-n",
            "lint-check",
            "jinja2-lint-check",
            "ACTIVATE=true",
            f"RENDERED_COOKIE_DIR={tmp_path / 'render'}",
        ],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    assert result.stdout.count("--no-input --output-dir") == 1
    for command in ("djlint", "ruff", "tomllint", "yamllint", "StrictEnvironment"):
        assert command in result.stdout
