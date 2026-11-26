#!/usr/bin/env python3
"""One-off migration: converts the crawled WordPress HTML of fchamberslaw.com into
Markdown content collections for the new Astro site.

Usage: python3 tools/migrate_wordpress.py <crawl_dir> <site_dir> <staging_dir>
  crawl_dir   folder with crawl.json + html/ (produced by the audit crawler)
  site_dir    the Astro project (site/)
  staging_dir where reference copies of old page content are written
"""
import io
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup
from markdownify import markdownify as md
from PIL import Image

CRAWL, SITE, STAGE = (Path(p) for p in sys.argv[1:4])
BASE = "https://www.fchamberslaw.com"
UA = {"User-Agent": "Mozilla/5.0 (site migration)"}
recs = json.load(open(CRAWL / "crawl.json"))
by_url = {r["url"]: r for r in recs}

IMG_DIR = SITE / "public" / "images"
_img_cache: dict[str, str] = {}

# Old posts to keep online but drop from search (thin, dated announcements or reposts).
NOINDEX_PATTERNS = [
    "covid", "coronavirus", "lockdown", "reopening", "curfew", "cabinet-meeting",
    "premier-and-governor", "governors-address", "elections-in-tci", "mark-reposted",
    "birthday-reflections", "golf", "soccer", "three-peat", "tcifa", "tciga",
    "national-day-of-prayer", "first-death", "elite-exodus", "summer-camp",
    "tci-courts-issue-a-court-calendar-for", "happy-human-rights-day",
]


def fetch_image(src: str, sub: str, max_w: int) -> str | None:
    if not src or src.startswith("data:"):
        return None
    url = urljoin(BASE, src)
    if "fchamberslaw.com" not in urlparse(url).netloc:
        return None
    key = f"{sub}:{url}"
    if key in _img_cache:
        return _img_cache[key]
    name = Path(urlparse(url).path).stem.lower()
    name = re.sub(r"[^a-z0-9-]+", "-", name).strip("-")[:80] + ".webp"
    out = IMG_DIR / sub / name
    try:
        if not out.exists():
            r = requests.get(url, headers=UA, timeout=60)
            r.raise_for_status()
            im = Image.open(io.BytesIO(r.content))
            if im.mode not in ("RGB", "RGBA"):
                im = im.convert("RGBA")
            if im.width > max_w:
                im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
            out.parent.mkdir(parents=True, exist_ok=True)
            im.save(out, "WEBP", quality=78, method=6)
        path = f"/images/{sub}/{name}"
    except Exception as e:  # noqa: BLE001
        print("  image failed", url, e)
        path = None
    _img_cache[key] = path
    return path


def soup_of(url):
    return BeautifulSoup(open(CRAWL / "html" / by_url[url]["file"], encoding="utf-8").read(), "lxml")


def jsonld(soup):
    out = {}
    for s in soup.find_all("script", type="application/ld+json"):
        txt = s.string or ""
        for k in ("datePublished", "dateModified"):
            m = re.search(rf'"{k}"\s*:\s*"([^"]+)"', txt)
            if m and k not in out:
                out[k] = m.group(1)[:10]
    return out


def clean_body(el, img_sub):
    for bad in el.select("script, style, noscript, form, iframe, .uagb-post-grid, .wp-block-uagb-post-grid, "
                         ".sharedaddy, .ast-related-posts, nav, .wp-block-buttons, .uagb-forms__outer-wrap"):
        bad.decompose()
    for a in el.find_all("a", href=True):
        h = a["href"]
        if "email-protection" in h:
            a.replace_with(a.get_text())
            continue
        if h.startswith(BASE):
            a["href"] = h[len(BASE):] or "/"
        if "866-691-0995" in a.get_text() or "8666910995" in h:
            a["href"] = "tel:+16493396275"
            a.string = "+1 649 339 6275"
    for img in el.find_all("img"):
        src = img.get("data-lazy-src") or img.get("data-src") or img.get("src")
        new = fetch_image(src, img_sub, 1400)
        if new:
            alt = (img.get("alt") or "").strip()
            img.attrs = {"src": new, "alt": alt}
        else:
            img.decompose()
    text = md(str(el), heading_style="ATX", bullets="-", strip=["span", "div", "figure", "figcaption"])
    text = text.replace("866-691-0995", "+1 649 339 6275")
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"[ \t]+\n", "\n", text)
    return text.strip()


def yaml_str(s):
    return json.dumps((s or "").strip(), ensure_ascii=False)


def migrate_blog():
    out_dir = SITE / "src" / "content" / "blog"
    out_dir.mkdir(parents=True, exist_ok=True)
    posts = [r for r in recs if "/blog/" in r["url"] and not r["url"].rstrip("/").endswith("/blog")]

    def one(r):
        slug = r["url"].rstrip("/").split("/")[-1]
        soup = soup_of(r["url"])
        body_el = soup.select_one(".wp-block-post-content") or soup.select_one(".entry-content")
        if body_el is None:
            return slug, None
        meta = jsonld(soup)
        og = soup.find("meta", property="og:image")
        hero = fetch_image(og["content"], "blog", 1400) if og and og.get("content") else None
        title = (r["h1"][0] if r["h1"] else r["title"]).strip()
        title = re.sub(r"\s*[-|–]\s*F Chambers.*$", "", title)
        body = clean_body(body_el, "blog")
        if body.startswith("# "):
            body = body.split("\n", 1)[1] if "\n" in body else ""
        noindex = any(p in slug for p in NOINDEX_PATTERNS) or r["words"] < 150
        fm = [
            "---",
            f"title: {yaml_str(title)}",
            f"description: {yaml_str((r['meta_desc'] or '')[:300])}",
            f"pubDate: {meta.get('datePublished', '2020-01-01')}",
            f"updatedDate: {meta.get('dateModified', meta.get('datePublished', '2020-01-01'))}",
        ]
        if hero:
            fm.append(f"heroImage: {yaml_str(hero)}")
        if noindex:
            fm.append("noindex: true")
        fm.append("---")
        (out_dir / f"{slug}.md").write_text("\n".join(fm) + "\n\n" + body + "\n", encoding="utf-8")
        return slug, noindex

    with ThreadPoolExecutor(6) as ex:
        res = list(ex.map(one, posts))
    print(f"blog: {len(res)} posts, {sum(1 for _, n in res if n)} set to noindex")


TEAM_ORDER = [
    ("mark-anthony-fulford", "Mark Anthony Fulford", "Managing Partner", "attorneys"),
    ("shanna-g-singh-nee-stephens", "Shanna G. Singh née Stephens", "Practice Manager", "attorneys"),
    ("ingrid-lee-clarke-bennett", "Ingrid Lee Clarke-Bennett", "Head of Civil Practice", "attorneys"),
    ("shanta-narinesingh", "Shanta Narinesingh", "Affiliate", "attorneys"),
    ("chloe-mc-millan", "Chloe Mc Millan", "Senior Associate", "attorneys"),
    ("christopher-malcolm", "Christopher Malcolm", "Affiliate (Former Attorney General, BVI)", "attorneys"),
    ("jerome-lynch-qc", "Jerome Lynch KC", "Criminal Barrister", "attorneys"),
    ("toni-ann-farquharson", "Toni-Ann Farquharson", "Associate Attorney", "attorneys"),
    ("archibald-lindsey", "Archibald Lindsay", "Associate Attorney", "attorneys"),
    ("lee-ann-mc-cune-brooks", "Lee-Ann Mc Cune-Brooks", "Corporate Manager, F Corporate", "corporate"),
    ("naomi-forbes", "Naomi Forbes", "F Corporate", "corporate"),
    ("shannon-m-wilkinson", "Shannon M. Wilkinson", "Debt Administration", "corporate"),
    ("servitre-smith", "Servitre Morley", "Head of Immigration Division", "immigration"),
    ("dadlie-metellus", "Dadlie Metellus", "Immigration Specialist", "immigration"),
    ("fleurette-garland", "Fleurette Garland", "Front Office Administrator", "administration"),
]

TEAM_PHOTOS = {  # portrait cards used on the old homepage carousel
    "mark-anthony-fulford": "/wp-content/uploads/2025/05/mark-a-fulford-team.png",
    "shanna-g-singh-nee-stephens": "/wp-content/uploads/2025/05/shanna-stephens-team.png",
    "ingrid-lee-clarke-bennett": "/wp-content/uploads/2025/05/ingrid-lee-clarke-bennett-team.png",
    "shanta-narinesingh": "/wp-content/uploads/2025/05/shanta-narinesingh-team.png",
    "chloe-mc-millan": "/wp-content/uploads/2025/06/chloe_team.png",
    "christopher-malcolm": "/wp-content/uploads/2025/05/christopher-malcolm-team.png",
    "jerome-lynch-qc": "/wp-content/uploads/2025/05/img-jerome-lynch-kc-attorny.png",
}


def homepage_team_photos():
    soup = soup_of(BASE + "/")
    found = {}
    for img in soup.find_all("img"):
        src = img.get("data-lazy-src") or img.get("src") or ""
        if "team" in src or "attorn" in src:
            a = img.find_parent("a") or img.find_parent("div")
            link = None
            par = img
            for _ in range(6):
                par = par.parent
                if par is None:
                    break
                lk = par.find("a", href=re.compile(r"/about/[^/]+/?$"))
                if lk:
                    link = lk["href"]
                    break
            if link:
                found.setdefault(link.rstrip("/").split("/")[-1], src)
    return found


def migrate_team():
    out_dir = SITE / "src" / "content" / "team"
    out_dir.mkdir(parents=True, exist_ok=True)
    photos = {**homepage_team_photos(), **TEAM_PHOTOS}
    for order, (slug, name, role, dept) in enumerate(TEAM_ORDER):
        url = f"{BASE}/about/{slug}/"
        soup = soup_of(url)
        el = soup.select_one(".entry-content")
        h1 = el.find("h1")
        if h1:
            h1.decompose()
        first_img = el.find("img")
        profile_src = first_img.get("data-lazy-src") or first_img.get("src") if first_img else None
        photo = fetch_image(photos.get(slug) or profile_src, "team", 800)
        for img in el.find_all("img"):
            img.decompose()
        for s in el.find_all(["strong", "b"]):
            if s.get_text(strip=True) in (role, "Managing Partner"):
                pass
        body = clean_body(el, "team")
        body = re.sub(r"^\*\*[^*]+\*\*\s*\n+", "", body)  # drop leading bold role line
        body = re.sub(r"^#+\s*Biography\s*\n+", "", body, flags=re.M)
        body = re.sub(r"^Email Us Now\s*\n+", "", body, flags=re.M)
        fm = ["---", f"name: {yaml_str(name)}", f"role: {yaml_str(role)}", f"department: {dept}",
              f"order: {order}", f"description: {yaml_str(by_url[url]['meta_desc'] or '')}"]
        if photo:
            fm.append(f"photo: {yaml_str(photo)}")
        fm.append("---")
        (out_dir / f"{slug}.md").write_text("\n".join(fm) + "\n\n" + body.strip() + "\n", encoding="utf-8")
    print(f"team: {len(TEAM_ORDER)} profiles")


def stage_pages():
    STAGE.mkdir(parents=True, exist_ok=True)
    for r in recs:
        if "/blog/" in r["url"] or "/about/" in r["url"].replace(BASE + "/about/", "X") and False:
            continue
        if "/blog/" in r["url"]:
            continue
        soup = soup_of(r["url"])
        el = soup.select_one(".entry-content")
        if not el:
            continue
        name = r["url"].replace(BASE, "").strip("/").replace("/", "__") or "home"
        (STAGE / f"{name}.md").write_text(md(str(el), heading_style="ATX"), encoding="utf-8")
    print("staged reference pages ->", STAGE)


def site_assets():
    for src, name in [("/wp-content/uploads/2025/05/logo.png", "logo"),
                      ("/wp-content/uploads/2025/05/footer-logo.png", "logo-footer"),
                      ("/wp-content/uploads/2025/06/about-image-1024x683.jpg", "office"),
                      ("/wp-content/uploads/2025/06/content-img-1.jpg", "providenciales"),
                      ("/wp-content/uploads/2025/05/content-img-1.png", "consultation")]:
        p = fetch_image(src, "site", 1600)
        print("asset", name, p)


if __name__ == "__main__":
    site_assets()
    migrate_team()
    migrate_blog()
    stage_pages()
