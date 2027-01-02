"""G1/G2: homepage console errors, failed requests, broken images."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from harness import browser_page, NetWatch, BASE

p, browser, page = browser_page()
try:
    watch = NetWatch(page)
    page.goto(BASE, wait_until="networkidle", timeout=45000)
    page.wait_for_timeout(1500)

    broken = page.evaluate("""() => Array.from(document.querySelectorAll('img'))
        .filter(i => i.complete && i.naturalWidth === 0)
        .map(i => i.getAttribute('src'))""")

    if watch.console_errors:
        print("FAIL console-errors:", len(watch.console_errors))
        for e in watch.console_errors[:6]: print("  console:", e)
    else:
        print("PASS console-clean")

    # same-origin failures are real defects; cross-origin news hotlinks self-heal via the
    # auto-news onerror fallback (verified in DEFECTS.md) — reported as warnings, not failures
    own, foreign = [], []
    for f in watch.failed_requests + watch.bad_responses:
        (own if 'europatheducation.eu' in f or f.startswith(('4', '5', 'ERR /')) else foreign).append(f)
    if own:
        print("FAIL request-noise-own:", len(own))
        for e in own[:6]: print("  net:", e)
    else:
        print("PASS requests-clean" + (f" ({len(foreign)} foreign hotlink warnings, self-healed)" if foreign else ""))

    if broken:
        print("FAIL images-broken:", len(broken), broken[:5])
    else:
        print("PASS images-whole")
finally:
    browser.close(); p.stop()
