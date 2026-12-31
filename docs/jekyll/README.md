# {{ site.title }}

[![License](https://img.shields.io/github/license/cookscodeinc/sphinx-cookiecutter)](LICENSE.md)

**Author:** {{ site.author }}  
**Version:** {{ site.version }}  

## Overview

{{ site.description }}  

***

**CI/CD Check List:**

* ![dependency-check](https://github.com/cookscodeinc/sphinx-cookiecutter/actions/workflows/dependency-check.yml/badge.svg)
* ![format-check](https://github.com/cookscodeinc/sphinx-cookiecutter/actions/workflows/format-check.yml/badge.svg)
* ![lint-check](https://github.com/cookscodeinc/sphinx-cookiecutter/actions/workflows/lint-check.yml/badge.svg)
* ![security-audit](https://github.com/cookscodeinc/sphinx-cookiecutter/actions/workflows/security-audit.yml/badge.svg)
* ![spellcheck](https://github.com/cookscodeinc/sphinx-cookiecutter/actions/workflows/spellcheck.yml/badge.svg)
* ![tests](https://github.com/cookscodeinc/sphinx-cookiecutter/actions/workflows/tests.yml/badge.svg)
* ![typecheck](https://github.com/cookscodeinc/sphinx-cookiecutter/actions/workflows/typecheck.yml/badge.svg)

***

## Usage Examples

**Example:** Pull from main branch.  
1. Pull Project with cookiecutter command:  
``` shell
$ cookiecutter git@github.com:cookscodeinc/sphinx-cookiecutter.git
```
**Example:** Pull from develop branch.  
1. Pull code from development branch while testing updates.  
``` shell
$ cookiecutter git@github.com:cookscodeinc/sphinx-cookiecutter.git --checkout develop
```

## Advance Examples

**Note:** The real intention of this project is to call it as a hook within other cookiecutter projects as shown below.  
**Explanation:** [ansible-galaxy-cookiecutter](https://github.com/cookscodeinc/ansible-galaxy-cookiecutter) template utilizes [nutri-matic](https://github.com/jcook3701/nutri-matic) hooks to pull both this documentation template along with [github-docs-cookiecutter](https://github.com/cookscodeinc/github-docs-cookiecutter) template into generated project ```$(PROJECT_ROOT)/docs/```.

Utilization of [nutri-matic](https://github.com/jcook3701/nutri-matic) is the optimal way of integrating this template in projects.  

***

## Getting Started

* [Requirements]({{ site.github_io_url }}/manual/setup-guide/requirements)
* [Installation guide]({{ site.github_io_url }}/manual/introduction/installation-guide)  

## Documentation

The {{ site.title }} documentation is available at [docs]({{ site.github_io_url }}).  

## Contributing

If you're interested in contributing to the {{ site.title }} project:  
* Start by reading the [contributing guide]({{ site.github_io_url }}/manual/developer-resources/contribute).  
* Learn how to setup your local environment, in our [developer guide]({{ site.github_io_url }}/manual/contribute/developer-guide).  
* Look through our [style guide]({{ site.github_io_url }}/manual/contribute/style-guides/index).  

## Authors Notes

1. This code currently works with cookiecutter (2.6+) from PyPi repositories.  

***

## License

{{ site.copyright }}  

This project is licensed under the **{{ site.license }} License**.  
See the [LICENSE]({{ site.repo_blob }}/LICENSE.md) file for the full license text.  

This code is also available under a commercial licence from Cook's Code, Inc.: contact@cookscodeinc.com.  

SPDX-License-Identifier: {{ site.license }}

## Local development

With Docker and the Compose plugin installed, run from the repository root:

```bash
make -C docs/jekyll run
```

Open [http://localhost:4000/sphinx-cookiecutter/](http://localhost:4000/sphinx-cookiecutter/).
The preview uses Ruby 3.3 in a container, mounts the site source read-only,
and reloads the browser when files change. No host Ruby is required.
The container uses your local user and group IDs to read private checkouts
without changing file permissions.
The first image build installs the gems; the pinned remote theme requires
network access. Existing Gemfile.lock dependencies are preserved. For a
new site without a lockfile, gems are resolved inside the image.

Press Ctrl+C to stop the server, or use `make -C docs/jekyll stop` to remove its container
and network. Stop one preview before starting another on the same ports.
For native development with Ruby 3.3, use `make -C docs/jekyll ruby-install` and
`make -C docs/jekyll jekyll-serve`.


## Generator release preparation

The generator repository itself prepares a checksummed source archive from
the exact production commit. The read-only Release Preparation workflow
retains the archive, manifest and checksums; it does not publish a release.

From a clean numbered feature checkout with development dependencies installed:

```shell
export RELEASE_BASELINE="<verified published commit>"
export PUBLISHED_VERSION="<verified published version>"
RELEASE_OUTPUT="$(mktemp -d)/prepared" make release-prepare
RELEASE_OUTPUT="$(mktemp -d)/candidate" make package-source
```

Review the version patch before applying it. Version metadata in the
generator, Makefile, generator input and Jekyll site is synchronized by
exact selectors. Direct release, tag, push and version mutation targets
are disabled. Publication requires a separate approved workflow.
