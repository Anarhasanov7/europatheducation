"""G6: internal links on the homepage resolve (sample-crawl)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from harness import browser_page, BASE

p, browser, page = browser_page()
try:
    page.goto(BASE, wait_until="networkidle", timeout=45000)
    links = page.evaluate("""() => Array.from(document.querySelectorAll('a[href]'))
      .map(a => a.getAttribute('href'))
      .filter(h => h && !h.startsWith('#') && !h.startsWith('mailto:') && !h.startsWith('tel:')
              && !h.startsWith('javascript') && !h.includes('://'))
      .filter((h, i, arr) => arr.indexOf(h) === i)""")
    dead = []
    checked = 0
    for h in links:
        url = BASE + (h if h.startswith("/") else "/" + h)
        try:
            resp = page.request.get(url, timeout=15000)
            checked += 1
            if resp.status >= 400:
                dead.append(f"{resp.status} {h}")
        except Exception as e:
            dead.append(f"ERR {h} {str(e)[:40]}")
    if dead:
        print(f"FAIL links-dead {len(dead)}/{checked}:")
        for d in dead[:8]: print(" ", d)
    else:
        print(f"PASS links-whole ({checked} internal links checked)")
finally:
    browser.close(); p.stop()
