"""Usage: .venv/bin/python src/scrape.py 161 180   (inclusive range)"""
import json, re, sys, time, tomllib, pathlib, requests, truststore
from bs4 import BeautifulSoup

truststore.inject_into_ssl()
ROOT = pathlib.Path(__file__).resolve().parent.parent
cfg = tomllib.loads((ROOT / "novel.toml").read_text())
RAW = ROOT / "raw"; RAW.mkdir(exist_ok=True)
S = requests.Session(); S.headers["User-Agent"] = "Mozilla/5.0"

def scrape(n):
    url = cfg["chapter_url"].format(base_url=cfg["base_url"], n=n)
    r = S.get(url, timeout=30)
    if r.status_code != 200:
        raise RuntimeError(f"{url} -> HTTP {r.status_code}")
    soup = BeautifulSoup(r.text, "lxml")
    box = soup.select_one("#content")
    # the visible .chapter-title is truncated by the site; the first <h4> in the body has the full title
    h4 = box.find("h4")
    full = h4.get_text(" ", strip=True) if h4 else ""
    full = re.split(r"\s*Translator:", full)[0]
    if not full:  # some chapters have no <h4>; fall back to the (possibly truncated) visible title
        full = soup.select_one(".chapter-title").get_text(strip=True).split(" - ", 1)[-1]
    # strip duplicated numbering prefixes: "Chapter 173:", "294 Chapter 253:", "49:" — but never "3-Stars"
    pats = [r"^\s*(?:Chapter\s+)?\d+\s*:\s*", r"^\s*\d+\s+(?=Chapter\b)", r"^\s*Chapter\s+\d+\s+[-–]\s+", r"^\s*Chapter\s+\d+\s+\d+\s*:\s*"]
    while True:
        new = full
        for pat in pats:
            new = re.sub(pat, "", new, flags=re.I)
        if new == full: break
        full = new
    title = f"Chapter {n} - {full.strip()}"
    paras = [p.get_text().strip() for p in box.find_all("p")]
    # the site injects a watermark ("innread.com", often in styled unicode letters, sometimes glued to a real paragraph)
    wm = re.compile(r"\s*(?:&nbsp;)?\s*[iі𝒊𝓲𝐢𝘪]\S{0,3}n+\S{0,3}r\S{0,3}e\S{0,3}a\S{0,3}d\S*\s*(?:&nbsp;)?\s*\S{0,3}c\S{0,3}o\S{0,3}m\b|[\U0001D400-\U0001D7FF]{2,}[^\n]*", re.I)
    cleaned = []
    for p in paras:
        lines = [l for l in p.split("\n")]
        keep = [l for l in lines if not (wm.fullmatch(l.strip()) or re.search(r"[\U0001D400-\U0001D7FF]", l) and len(l.strip()) < 40)]
        p = "\n".join(keep).strip()
        p = re.sub(r"\s*[\U0001D400-\U0001D7FF][^\n]{0,40}$", "", p).strip()  # watermark glued to the end of a paragraph
        if p: cleaned.append(p)
    paras = cleaned
    return {"n": n, "url": url, "title": title, "paragraphs": paras}

if __name__ == "__main__":
    a, b = int(sys.argv[1]), int(sys.argv[2])
    for n in range(a, b + 1):
        f = RAW / f"{n:04d}.json"
        if f.exists():
            print(f"skip {n} (cached)"); continue
        d = scrape(n)
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1))
        print(f"{n}: {d['title']}  ({sum(len(p.split()) for p in d['paragraphs'])} words)")
        time.sleep(cfg["delay_seconds"])
