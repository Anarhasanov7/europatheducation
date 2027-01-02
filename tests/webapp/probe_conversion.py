"""G5: the REAL conversion funnel — contact form on the homepage, login.html for applications."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from harness import browser_page, BASE

p, browser, page = browser_page()
try:
    fails = []
    # 1. the on-page contact form: anchor target exists, a <form> with inputs lives there
    page.goto(BASE, wait_until="networkidle", timeout=45000)
    # the contact form is intentionally div-based with a JS submit (sendContactForm), not a
    # <form> element — the honest structural check is inputs + submitter + handler present;
    # the behavioral proof (fill, post, visible feedback) lives in test_contact_feedback.py
    state = page.evaluate("""() => {
      const anchor = document.getElementById('contact-form');
      const inputs = anchor ? anchor.querySelectorAll('input, textarea').length : 0;
      const btn = document.getElementById('cf-submit');
      return { anchor: !!anchor, inputs, btn: !!btn, handler: typeof sendContactForm === 'function' };
    }""")
    if not state["anchor"]:
        fails.append("#contact-form anchor missing — nav «Контакты» dead-ends")
    elif state["inputs"] < 4 or not state["btn"] or not state["handler"]:
        fails.append(f"contact form incomplete: {state}")
    else:
        print(f"  contact form: {state['inputs']} inputs, submitter wired, handler defined")

    # 2. login.html — the «Подать заявку» path
    resp = page.goto(BASE + "/login.html", wait_until="domcontentloaded", timeout=30000)
    lforms = page.evaluate("() => document.querySelectorAll('form').length")
    linputs = page.evaluate("() => document.querySelectorAll('input').length")
    if (resp.status if resp else 0) >= 400:
        fails.append(f"login.html status={resp.status}")
    elif lforms == 0 or linputs == 0:
        fails.append(f"login.html has no usable form (forms={lforms} inputs={linputs})")
    else:
        print(f"  login.html: 200, {lforms} form(s), {linputs} inputs")

    if fails:
        print("FAIL conversion-broken:")
        for f in fails: print(" ", f)
    else:
        print("PASS conversion-paths")
finally:
    browser.close(); p.stop()
