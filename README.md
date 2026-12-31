<!--
  Auto-generated file. Do not edit directly.
  Edit docs/jekyll/README.md instead.
  Run ```make readme``` to regenerate this file
-->
<h1 id="sphinx-cookiecutter">sphinx-cookiecutter</h1>

<p><a href="LICENSE.md"><img src="https://img.shields.io/github/license/cookscodeinc/sphinx-cookiecutter" alt="License" /></a></p>

<p><strong>Author:</strong> Jared W. Cook<br />
<strong>Version:</strong> 0.1.0</p>

<h2 id="overview">Overview</h2>

<p>sphinx cookiecutter template generation.</p>

<hr />

<p><strong>CI/CD Check List:</strong></p>

<ul>
  <li><img src="https://github.com/cookscodeinc/sphinx-cookiecutter/actions/workflows/dependency-check.yml/badge.svg" alt="dependency-check" /></li>
  <li><img src="https://github.com/cookscodeinc/sphinx-cookiecutter/actions/workflows/format-check.yml/badge.svg" alt="format-check" /></li>
  <li><img src="https://github.com/cookscodeinc/sphinx-cookiecutter/actions/workflows/lint-check.yml/badge.svg" alt="lint-check" /></li>
  <li><img src="https://github.com/cookscodeinc/sphinx-cookiecutter/actions/workflows/security-audit.yml/badge.svg" alt="security-audit" /></li>
  <li><img src="https://github.com/cookscodeinc/sphinx-cookiecutter/actions/workflows/spellcheck.yml/badge.svg" alt="spellcheck" /></li>
  <li><img src="https://github.com/cookscodeinc/sphinx-cookiecutter/actions/workflows/tests.yml/badge.svg" alt="tests" /></li>
  <li><img src="https://github.com/cookscodeinc/sphinx-cookiecutter/actions/workflows/typecheck.yml/badge.svg" alt="typecheck" /></li>
</ul>

<hr />

<h2 id="usage-examples">Usage Examples</h2>

<p><strong>Example:</strong> Pull from main branch.</p>
<ol>
  <li>Pull Project with cookiecutter command:
    <div class="language-shell highlighter-rouge"><div class="highlight"><pre class="highlight"><code><span class="nv">$ </span>cookiecutter git@github.com:cookscodeinc/sphinx-cookiecutter.git
</code></pre></div>    </div>
    <p><strong>Example:</strong> Pull from develop branch.</p>
  </li>
  <li>Pull code from development branch while testing updates.
    <div class="language-shell highlighter-rouge"><div class="highlight"><pre class="highlight"><code><span class="nv">$ </span>cookiecutter git@github.com:cookscodeinc/sphinx-cookiecutter.git <span class="nt">--checkout</span> develop
</code></pre></div>    </div>
  </li>
</ol>

<h2 id="advance-examples">Advance Examples</h2>

<p><strong>Note:</strong> The real intention of this project is to call it as a hook within other cookiecutter projects as shown below.<br />
<strong>Explanation:</strong> <a href="https://github.com/cookscodeinc/ansible-galaxy-cookiecutter">ansible-galaxy-cookiecutter</a> template utilizes <a href="https://github.com/jcook3701/nutri-matic">nutri-matic</a> hooks to pull both this documentation template along with <a href="https://github.com/cookscodeinc/github-docs-cookiecutter">github-docs-cookiecutter</a> template into generated project <code class="language-plaintext highlighter-rouge">$(PROJECT_ROOT)/docs/</code>.</p>

<p>Utilization of <a href="https://github.com/jcook3701/nutri-matic">nutri-matic</a> is the optimal way of integrating this template in projects.</p>

<hr />

<h2 id="getting-started">Getting Started</h2>

<ul>
  <li><a href="https://cookscodeinc.github.io/sphinx-cookiecutter/manual/setup-guide/requirements">Requirements</a></li>
  <li><a href="https://cookscodeinc.github.io/sphinx-cookiecutter/manual/introduction/installation-guide">Installation guide</a></li>
</ul>

<h2 id="documentation">Documentation</h2>

<p>The sphinx-cookiecutter documentation is available at <a href="https://cookscodeinc.github.io/sphinx-cookiecutter">docs</a>.</p>

<h2 id="contributing">Contributing</h2>

<p>If you’re interested in contributing to the sphinx-cookiecutter project:</p>
<ul>
  <li>Start by reading the <a href="https://cookscodeinc.github.io/sphinx-cookiecutter/manual/developer-resources/contribute">contributing guide</a>.</li>
  <li>Learn how to setup your local environment, in our <a href="https://cookscodeinc.github.io/sphinx-cookiecutter/manual/contribute/developer-guide">developer guide</a>.</li>
  <li>Look through our <a href="https://cookscodeinc.github.io/sphinx-cookiecutter/manual/contribute/style-guides/index">style guide</a>.</li>
</ul>

<h2 id="authors-notes">Authors Notes</h2>

<ol>
  <li>This code currently works with cookiecutter (2.6+) from PyPi repositories.</li>
</ol>

<hr />

<h2 id="license">License</h2>

<p>Copyright (c) 2025-2026, Jared W. Cook</p>

<p>This project is licensed under the <strong>AGPL-3.0-or-later License</strong>.<br />
See the <a href="https://github.com/cookscodeinc/sphinx-cookiecutter/blob/main/LICENSE.md">LICENSE</a> file for the full license text.</p>

<p>This code is also available under a commercial licence from Cook's Code, Inc.: contact@cookscodeinc.com.</p>

<p>SPDX-License-Identifier: AGPL-3.0-or-later</p>

<h2 id="local-development">Local development</h2>

<p>With Docker and the Compose plugin installed, run from the repository root:</p>

<div class="language-bash highlighter-rouge"><div class="highlight"><pre class="highlight"><code>make <span class="nt">-C</span> docs/jekyll run
</code></pre></div></div>

<p>Open <a href="http://localhost:4000/sphinx-cookiecutter/">http://localhost:4000/sphinx-cookiecutter/</a>.
The preview uses Ruby 3.3 in a container, mounts the site source read-only,
and reloads the browser when files change. No host Ruby is required.
The container uses your local user and group IDs to read private checkouts
without changing file permissions.
The first image build installs the gems; the pinned remote theme requires
network access. Existing Gemfile.lock dependencies are preserved. For a
new site without a lockfile, gems are resolved inside the image.</p>

<p>Press Ctrl+C to stop the server, or use <code class="language-plaintext highlighter-rouge">make -C docs/jekyll stop</code> to remove its container
and network. Stop one preview before starting another on the same ports.
For native development with Ruby 3.3, use <code class="language-plaintext highlighter-rouge">make -C docs/jekyll ruby-install</code> and
<code class="language-plaintext highlighter-rouge">make -C docs/jekyll jekyll-serve</code>.</p>

<h2 id="generator-release-preparation">Generator release preparation</h2>

<p>The generator repository itself prepares a checksummed source archive from
the exact production commit. The read-only Release Preparation workflow
retains the archive, manifest and checksums; it does not publish a release.</p>

<p>From a clean numbered feature checkout with development dependencies installed:</p>

<div class="language-shell highlighter-rouge"><div class="highlight"><pre class="highlight"><code><span class="nb">export </span><span class="nv">RELEASE_BASELINE</span><span class="o">=</span><span class="s2">"&lt;verified published commit&gt;"</span>
<span class="nb">export </span><span class="nv">PUBLISHED_VERSION</span><span class="o">=</span><span class="s2">"&lt;verified published version&gt;"</span>
<span class="nv">RELEASE_OUTPUT</span><span class="o">=</span><span class="s2">"</span><span class="si">$(</span><span class="nb">mktemp</span> <span class="nt">-d</span><span class="si">)</span><span class="s2">/prepared"</span> make release-prepare
<span class="nv">RELEASE_OUTPUT</span><span class="o">=</span><span class="s2">"</span><span class="si">$(</span><span class="nb">mktemp</span> <span class="nt">-d</span><span class="si">)</span><span class="s2">/candidate"</span> make package-source
</code></pre></div></div>

<p>Review the version patch before applying it. Version metadata in the
generator, Makefile, generator input and Jekyll site is synchronized by
exact selectors. Direct release, tag, push and version mutation targets
are disabled. Publication requires a separate approved workflow.</p>
