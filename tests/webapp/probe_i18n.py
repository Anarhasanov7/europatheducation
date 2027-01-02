"""G4: language switch changes visible content, both directions."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from harness import browser_page, BASE

p, browser, page = browser_page()
try:
    page.goto(BASE, wait_until="networkidle", timeout=45000)
    page.wait_for_timeout(800)
    h1_ru = page.evaluate("() => (document.querySelector('h1')||{}).textContent || ''")
    page.click("#lang-en")
    page.wait_for_timeout(1200)
    h1_en = page.evaluate("() => (document.querySelector('h1')||{}).textContent || ''")
    page.click("#lang-ru")
    page.wait_for_timeout(1200)
    h1_back = page.evaluate("() => (document.querySelector('h1')||{}).textContent || ''")
    if h1_ru != h1_en and h1_back == h1_ru and len(h1_en) > 10:
        print("PASS i18n-switch")
        print(f"  RU: {h1_ru.strip()[:50]!r} -> EN: {h1_en.strip()[:50]!r}")
    else:
        print(f"FAIL i18n-static ru={h1_ru.strip()[:30]!r} en={h1_en.strip()[:30]!r} back={h1_back.strip()[:30]!r}")
finally:
    browser.close(); p.stop()
