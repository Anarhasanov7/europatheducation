# Defect ledger — webapp pass 2027-01-02

## D1: contact-form feedback invisible in all cases
- found: probe_conversion + behavioral measurement — class `form-status error` applied but computed `display: none`
- root cause: `sendContactForm()` wrote inline `status.style.display='none'` on reset and never cleared it; inline styles beat the `.error`/`.success` classes whose only visibility mechanism is CSS `display:block`. Every visitor — validation error OR successful submit — saw nothing.
- fix: removed the redundant inline-style line (the className reset alone hides it via the base rule)
- proof: `test_contact_feedback.py` — RED on unfixed live (both paths FAIL), GREEN on fixed tree (both pass, incl. mocked-success path)
- status: fixed

## D2: lightbox viewer img with no src attribute
- found: probe_homepage — one broken img (src=None)
- investigation: `#lvImg` is the lightbox stage; JS assigns src on open. Behavioral probe: click thumb → overlay opens, image renders (naturalWidth 1405) — no user-facing breakage
- fix: transparent-pixel data-URI src — valid HTML, audit noise dead, zero behavior change
- status: fixed

## Waivers: none

## Probe results (live, this pass)
- console-clean PASS · requests-clean PASS · links-whole PASS (37 internal) · i18n-switch PASS · chat-answers PASS (Alisa replies from KB) · mobile-nav PASS (12 primary links) · conversion-paths PASS after probe correction (login.html funnel + on-page contact form; initial FAILs were probe artifacts — `apply.html` is linked from nowhere, `confirm-consultation.html` is a noindex post-submit page correctly formless)

## Waiver W1: cross-origin news hotlink failures
- observed: `portalcdn.spa.gov.sa ... ERR_BLOCKED_BY_ORB` — source-site CDNs sometimes block hotlinking
- why not a defect: the auto-news embeds carry `onerror` fallback to a self-hosted default hero — user-facing images self-heal, verified in the DOM (broken-image count excludes them)
- why not fixed: proxying/hosting third-party news images is an architectural change to the auto-news pipeline, outside this pass
- gate impact: probe_homepage counts only same-origin failures as defects; foreign hotlink noise is a reported warning
