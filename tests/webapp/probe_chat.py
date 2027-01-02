"""G3: chat widget opens and answers a typed question from its knowledge base."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from harness import browser_page, BASE

p, browser, page = browser_page()
try:
    page.goto(BASE, wait_until="networkidle", timeout=45000)
    page.click("#epChatLauncher")
    page.wait_for_timeout(800)
    visible = page.evaluate("""() => { const w = document.getElementById('epChatWindow');
        const r = w.getBoundingClientRect(); return r.width > 50 && r.height > 50 &&
        getComputedStyle(w).display !== 'none' && getComputedStyle(w).visibility !== 'hidden'; }""")
    if not visible:
        print("FAIL chat-window-hidden"); raise SystemExit(0)

    bits = page.evaluate("""() => ({
      input: !!document.querySelector('#epChatWindow input, #epChatWindow textarea'),
      inputSel: (document.querySelector('#epChatWindow input')||{}).id || null,
      msgs: document.querySelectorAll('#epChatWindow [class*="msg"], #epChatWindow [class*="bubble"]').length
    })""")
    if not bits["input"]:
        print("FAIL chat-no-input", bits); raise SystemExit(0)

    before = page.evaluate("""() => document.querySelectorAll('#epChatWindow [class*=msg], #epChatWindow [class*=bubble]').length""")
    page.fill("#epChatWindow input", "сколько стоит полный пакет?")
    page.press("#epChatWindow input", "Enter")
    page.wait_for_timeout(3500)
    after = page.evaluate("""() => document.querySelectorAll('#epChatWindow [class*=msg], #epChatWindow [class*=bubble]').length""")
    last = page.evaluate("""() => { const ms = document.querySelectorAll('#epChatWindow [class*=msg], #epChatWindow [class*=bubble]');
      return ms.length ? ms[ms.length-1].textContent.trim().slice(0, 120) : ''; }""")
    if after > before and len(last) > 30:
        print("PASS chat-answers")
        print("  reply preview:", last[:90])
    else:
        print(f"FAIL chat-no-reply before={before} after={after}")
finally:
    browser.close(); p.stop()
