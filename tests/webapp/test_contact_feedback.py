"""The contact form must SHOW its feedback. Defect measured 2027-01-02: the JS reset writes
inline `style.display='none'` and never clears it, so the .error/.success classes — whose
only visibility mechanism is the CSS display:block — lose the cascade. Every visitor who
submits the site's primary contact form sees nothing at all."""
import sys, os, unittest
sys.path.insert(0, os.path.dirname(__file__))
from harness import browser_page, BASE


def measure(with_mock=False):
    p, browser, page = browser_page()
    try:
        if with_mock:
            page.route("**/functions/v1/send-contact",
                       lambda route: route.fulfill(status=200, content_type="application/json",
                                                   body='{"success": true}'))
        page.goto(BASE, wait_until="networkidle", timeout=45000)
        page.evaluate("() => document.getElementById('contact-form').scrollIntoView()")
        page.wait_for_timeout(400)
        return page, browser, p
    except Exception:
        browser.close(); p.stop(); raise


class TestContactFeedback(unittest.TestCase):

    def test_error_feedback_is_visible(self):
        page, browser, p = measure()
        try:
            page.fill("#cf-name", "Test")          # deliberately incomplete -> error path
            page.click("#cf-submit")
            page.wait_for_timeout(800)
            st = page.evaluate("""() => { const el = document.getElementById('cf-status');
              return { cls: el.className, visible: el.offsetHeight > 0,
                       text: el.textContent.trim().slice(0, 40) }; }""")
            self.assertIn("error", st["cls"], f"error class not applied: {st}")
            self.assertTrue(st["visible"], f"error feedback INVISIBLE to the user: {st}")
        finally:
            browser.close(); p.stop()

    def test_success_feedback_is_visible(self):
        page, browser, p = measure(with_mock=True)
        try:
            for sel, val in [("#cf-name", "T"), ("#cf-email", "t@t.co"), ("#cf-phone", "+39"),
                             ("#cf-message", "hi")]:
                page.fill(sel, val)
            page.click("#cf-submit")
            page.wait_for_timeout(1500)
            st = page.evaluate("""() => { const el = document.getElementById('cf-status');
              return { cls: el.className, visible: el.offsetHeight > 0 }; }""")
            self.assertIn("success", st["cls"], f"success class not applied: {st}")
            self.assertTrue(st["visible"], f"success feedback INVISIBLE to the user: {st}")
        finally:
            browser.close(); p.stop()


if __name__ == "__main__":
    unittest.main()
