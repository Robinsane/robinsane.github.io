"""
Wikker website builder.
Transforms content/*.md → _site/ using templates/base.html.
"""

import datetime
import os
import shutil
from urllib.parse import urlsplit

import markdown
import yaml
from markdown.extensions import Extension
from markdown.treeprocessors import Treeprocessor

CONTENT_DIR  = "content"
TEMPLATE_DIR = "templates"
STATIC_DIR   = "static"
OUTPUT_DIR   = "_site"
BASE_URL      = "https://wikker.be"


def clean_output():
    if os.path.exists(OUTPUT_DIR):
        shutil.rmtree(OUTPUT_DIR)
    os.makedirs(OUTPUT_DIR)


def copy_static():
    dst = os.path.join(OUTPUT_DIR, "static")
    shutil.copytree(STATIC_DIR, dst)


def load_template():
    with open(os.path.join(TEMPLATE_DIR, "base.html"), encoding="utf-8") as f:
        return f.read()


def parse_front_matter(raw):
    if raw.startswith("---"):
        parts = raw.split("---", 2)
        if len(parts) >= 3:
            meta = yaml.safe_load(parts[1]) or {}
            body = parts[2].lstrip("\n")
            return meta, body
    return {}, raw


def discover_pages():
    pages = []
    for filename in sorted(os.listdir(CONTENT_DIR)):
        if not filename.endswith(".md"):
            continue
        path = os.path.join(CONTENT_DIR, filename)
        with open(path, encoding="utf-8") as f:
            raw = f.read()
        meta, body = parse_front_matter(raw)
        pages.append({"meta": meta, "body": body, "filename": filename})
    return pages


def resolve_paths(meta):
    slug = meta.get("slug", "")
    if slug == "":
        out_path = os.path.join(OUTPUT_DIR, "index.html")
        canonical = meta.get("canonical_url", BASE_URL + "/")
    elif slug == "404":
        out_path = os.path.join(OUTPUT_DIR, "404.html")
        canonical = BASE_URL + "/404.html"
    else:
        out_path = os.path.join(OUTPUT_DIR, slug, "index.html")
        canonical = meta.get("canonical_url", BASE_URL + "/" + slug + "/")
    return out_path, canonical


class ExternalLinksProcessor(Treeprocessor):
    def run(self, root):
        internal_hosts = {urlsplit(BASE_URL).hostname, "www." + urlsplit(BASE_URL).hostname}
        for link in root.iter("a"):
            url = urlsplit(link.get("href", ""))
            if (url.scheme in ("http", "https") or (not url.scheme and url.netloc)) and url.hostname not in internal_hosts:
                link.set("target", "_blank")
                rel = link.get("rel", "").split()
                if "noopener" not in rel:
                    rel.append("noopener")
                link.set("rel", " ".join(rel))


class ExternalLinksExtension(Extension):
    def extendMarkdown(self, md):
        md.treeprocessors.register(ExternalLinksProcessor(md), "external_links", 5)


def convert_markdown(body):
    md = markdown.Markdown(extensions=["extra", "md_in_html", "smarty", "toc", ExternalLinksExtension()])
    return md.convert(body)


def build_nav(pages, current_slug):
    nav_pages = sorted(
        [p for p in pages if p["meta"].get("in_nav", False)],
        key=lambda p: p["meta"].get("nav_order", 99),
    )
    items = []
    for p in nav_pages:
        slug = p["meta"].get("slug", "")
        href = "/" if slug == "" else f"/{slug}/"
        label = p["meta"].get("nav_label") or p["meta"].get("title", "")
        active = ' aria-current="page"' if slug == current_slug else ""
        items.append(f'<li><a href="{href}"{active}>{label}</a></li>')
    return "<ul>\n" + "\n".join(items) + "\n</ul>"


def build_footer(pages):
    footer_pages = [p for p in pages if p["meta"].get("in_footer", False)]
    links = []
    for p in footer_pages:
        slug = p["meta"].get("slug", "")
        href = f"/{slug}/"
        label = p["meta"].get("footer_label") or p["meta"].get("title", "")
        links.append(f'<a href="{href}">{label}</a>')
    links.append('<a href="mailto:info@wikker.be">info@wikker.be</a>')
    return "\n".join(links)


def render_page(template, page, pages):
    meta     = page["meta"]
    out_path, canonical = resolve_paths(meta)
    slug     = meta.get("slug", "")

    content_html = convert_markdown(page["body"])
    nav_html     = build_nav(pages, slug)
    footer_html  = build_footer(pages)

    title       = "Wikker"
    description = meta.get("description", "")
    page_class  = meta.get("page_class", "")
    lang        = meta.get("lang", "nl-BE")
    noindex     = meta.get("noindex", False)
    robots_meta = '<meta name="robots" content="noindex, nofollow">' if noindex else ""
    year        = str(datetime.date.today().year)

    html = template
    for placeholder, value in [
        ("{{lang}}",         lang),
        ("{{title}}",        title),
        ("{{description}}",  description),
        ("{{canonical}}",    canonical),
        ("{{robots_meta}}", robots_meta),
        ("{{page_class}}",   page_class),
        ("{{nav}}",          nav_html),
        ("{{content}}",      content_html),
        ("{{footer_links}}", footer_html),
        ("{{year}}",         year),
    ]:
        html = html.replace(placeholder, value)

    return html, out_path


def write_page(html, out_path):
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)


def generate_sitemap(pages):
    today = datetime.date.today().isoformat()
    urls  = []
    for page in pages:
        meta  = page["meta"]
        slug  = meta.get("slug", "")
        if meta.get("noindex", False) or slug == "404":
            continue
        loc     = BASE_URL + "/" if slug == "" else f"{BASE_URL}/{slug}/"
        lastmod = meta.get("lastmod", today)
        urls.append(f"  <url><loc>{loc}</loc><lastmod>{lastmod}</lastmod></url>")

    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls) + "\n"
        '</urlset>\n'
    )
    with open(os.path.join(OUTPUT_DIR, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(xml)


def generate_robots():
    content = (
        "User-agent: *\n"
        "Allow: /\n"
        f"Sitemap: {BASE_URL}/sitemap.xml\n"
    )
    with open(os.path.join(OUTPUT_DIR, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(content)


def generate_cname():
    with open(os.path.join(OUTPUT_DIR, "CNAME"), "w", encoding="utf-8") as f:
        f.write("wikker.be\n")


def main():
    clean_output()
    copy_static()
    template = load_template()
    pages    = discover_pages()

    for page in pages:
        html, out_path = render_page(template, page, pages)
        write_page(html, out_path)
        print(f"  gebouwd: {out_path}")

    generate_sitemap(pages)
    generate_robots()
    generate_cname()
    print("Klaar.")


if __name__ == "__main__":
    main()
