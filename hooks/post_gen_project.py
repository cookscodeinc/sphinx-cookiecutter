# post_gen_project.py for sphinx-cookiecutter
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
import os
import sys
from pathlib import Path


def main() -> None:
    """Keep documentation generation isolated and honor explicit setup flags."""
    context = json.loads(json.loads(r'''{{ cookiecutter | jsonify | tojson }}'''))  # fmt: skip
    if not isinstance(context, dict):
        raise ValueError("Invalid Sphinx template context.")
    if os.getenv("CI") or context.get("_is_sub_template"):
        return
    source = Path(json.loads(r'''{{ template_source_path() | tojson }}'''))  # fmt: skip
    sys.path.insert(0, str(source / ".cookiecutter_includes" / "hooks"))
    from core.bash import make  # noqa: PLC0415
    from post_gen_logic.make import get_make_cmds  # noqa: PLC0415

    os.environ["COOKIECUTTER_HOOKS"] = "true"
    for command in get_make_cmds(context):
        make(command)


if __name__ == "__main__":
    main()
