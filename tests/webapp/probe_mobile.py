"""G7: mobile viewport — nav exposes primary links."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from harness import browser_page, BASE

p, browser, page = browser_page(viewport={"width": 390, "height": 844})
try:
    page.goto(BASE, wait_until="networkidle", timeout=45000)
    page.wait_for_timeout(800)
    state = page.evaluate("""() => {
      const nav = document.querySelector('nav');
      const links = nav ? Array.from(nav.querySelectorAll('a')) : [];
      const visLinks = links.filter(a => !!(a.offsetWidth || a.offsetHeight)).length;
      const burger = document.querySelector('[class*=burger], [class*=menu-toggle], [class*=hamburger], #menuBtn, #navToggle');
      return { visLinks, totalLinks: links.length, burger: burger ? (burger.id || burger.className) : null,
               navDisplay: nav ? getComputedStyle(nav).display : 'no-nav' };
    }""")
    print("  mobile nav state:", state)
    if state["visLinks"] == 0 and state["burger"]:
        page.click(f"#{state['burger']}" if not state['burger'].startswith(('burger','menu','hamb')) else f".{state['burger'].split()[0]}")
        page.wait_for_timeout(600)
        after = page.evaluate("() => Array.from(document.querySelectorAll('nav a')).filter(a => !!(a.offsetWidth || a.offsetHeight)).length")
        if after > 0:
            print(f"PASS mobile-nav (burger opens {after} links)")
        else:
            print("FAIL mobile-nav-closed")
    elif state["visLinks"] > 0:
        print(f"PASS mobile-nav ({state['visLinks']} links visible)")
    else:
        print("FAIL mobile-no-nav-no-burger")
finally:
    browser.close(); p.stop()
