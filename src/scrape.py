"""Usage: .venv/bin/python src/scrape.py 161 180   (inclusive range)"""
import json, sys, time, tomllib, pathlib, requests, truststore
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
    title = soup.select_one(".chapter-title").get_text(strip=True)
    box = soup.select_one("#content")
    paras = [p.get_text().strip() for p in box.find_all("p")]
    paras = [p for p in paras if p]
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
