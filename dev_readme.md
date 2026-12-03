# Wikker website

Static website for wikker.be. Dutch-language (nl-BE), targets Flemish SMEs and nonprofits.

## Stack

- **Content**: Markdown files in `content/` with YAML front matter
- **Build**: `build.py` — Python script using `Markdown` + `PyYAML`
- **Template**: `templates/base.html` — `{{placeholder}}` substitution
- **CSS**: `static/style.css` — single file, CSS variables for theming
- **Hosting**: GitHub Pages via GitHub Actions (`actions/deploy-pages`)
- **No JavaScript** anywhere on the site

## Local development

With [uv](https://docs.astral.sh/uv/) installed, run from the project root:

```powershell
uv venv .venv
.venv\Scripts\Activate.ps1
uv pip install -r requirements.txt
uv run build.py
python -m http.server 8000 --directory _site
# Open http://localhost:8000; press Ctrl+C to stop the server.
```

Activation makes `python` refer to the virtual environment. Activate it again
in each new terminal session; use `deactivate` to exit. uv also automatically
finds the project's `.venv`, so the install command needs no `--python` flag.

If you prefer to skip activation, run `.venv\Scripts\python.exe` instead of
`python` on Windows (or `.venv/bin/python` on macOS/Linux).

On macOS/Linux:

```bash
uv venv .venv
source .venv/bin/activate
uv pip install -r requirements.txt
python build.py
python -m http.server 8000 --directory _site
```

GitHub Actions uses Python 3.12 from `actions/setup-python`, installs dependencies
with `pip install -r requirements.txt`, and runs `python build.py`. Its build
runs on a fresh runner, so the workflow does not create a `.venv`.

## Adding or editing a page

1. Edit or create a `.md` file in `content/`
2. YAML front matter controls title, description, slug, navigation placement
3. Run `python build.py` locally to preview
4. Push to `master` — GitHub Actions builds and deploys automatically

External HTTP(S) links in Markdown open in a new tab with `rel="noopener"`.
Internal links and email links keep their default behavior. For raw HTML links,
add `target="_blank" rel="noopener"` explicitly when needed.

## Front matter schema

```yaml
---
title: "Page title — Wikker"
description: "Meta description in Dutch."
slug: ""             # "" = home; "aan-de-slag" etc.; "404" = special
page_class: "page-home"
in_nav: true
nav_label: "Home"
nav_order: 1
in_footer: false
footer_label: ""
noindex: false
lastmod: "2026-12-02"   # optional; defaults to build date in sitemap
---
```

## GitHub Pages setup (one-time)

In the GitHub repo: Settings → Pages → Source → **GitHub Actions**.

Under **Build and deployment**, the source must be **GitHub Actions** so the
workflow publishes the generated `_site/index.html`. Check that both the `build`
and `deploy` jobs succeed.

### Connect wikker.be

1. Open https://github.com/Robinsane/robinsane.github.io/settings/pages.
2. Keep the publishing source set to **GitHub Actions**. Under **Custom domain**,
   enter `wikker.be` and click **Save** before changing DNS.
3. In the domain's DNS control panel, replace the existing apex (`@`) A record
   with all four records below. Replace the existing `www` A/AAAA records with
   the CNAME below. Some providers use a blank name instead of `@`.

   | Type | Name | Value |
   | --- | --- | --- |
   | A | @ | 185.199.108.153 |
   | A | @ | 185.199.109.153 |
   | A | @ | 185.199.110.153 |
   | A | @ | 185.199.111.153 |
   | CNAME | www | robinsane.github.io |

4. Remove the old apex AAAA record pointing to `2a06:2ec0:1::ffed` (and any
   other apex A/AAAA records pointing elsewhere). IPv6 is optional; to keep it,
   replace the apex AAAA records with these four GitHub Pages addresses:
   `2606:50c0:8000::153`, `2606:50c0:8001::153`, `2606:50c0:8002::153`, and
   `2606:50c0:8003::153`.
5. Preserve the domain's MX and email-related TXT records. These website changes
   do not require changing nameservers or email settings.
6. Wait for the DNS check and certificate provisioning in GitHub Pages settings,
   then enable **Enforce HTTPS**. DNS propagation and HTTPS availability can take
   up to 24 hours. Test both https://wikker.be/ and https://www.wikker.be/;
   the latter should redirect to the former.

The builder already uses `https://wikker.be` for canonical URLs, the sitemap,
and robots.txt. It also emits `_site/CNAME`, but GitHub ignores that file for
Actions deployments: the **Custom domain** repository setting is required.

Verify DNS in PowerShell:

```powershell
Resolve-DnsName wikker.be -Type A
Resolve-DnsName wikker.be -Type AAAA
Resolve-DnsName www.wikker.be -Type CNAME
```

GitHub's reference:
[Managing a custom domain](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site).

If the homepage displays the repository README as HTML, Pages may be publishing
the repository root instead of the workflow's generated site. Check the source
setting above and rerun the deployment. Renaming `README.md` to `dev_readme.md`
keeps development documentation separate, but does not fix the publishing source
by itself.
