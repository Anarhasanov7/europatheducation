# Gates: live-site webapp testing pass for europatheducation.eu

OWNS: europatheducation/** (test harness tests/ + any defect fixes found)

Scope: playwright-drive the live site as a real visitor — homepage health, interactive widgets, conversion flow, mobile — fix whatever is broken in the tree, and prove it.

- [ ] G1: homepage loads with zero console errors and zero failed requests
  CHECK: sh -c 'python3.14 tests/webapp/probe_homepage.py 2>/dev/null | grep -q "^PASS console-clean" && echo HOME-CLEAN'
  EXPECT: HOME-CLEAN

- [ ] G2: every image on the homepage renders (no broken img, naturalWidth > 0)
  CHECK: sh -c 'python3.14 tests/webapp/probe_homepage.py 2>/dev/null | grep -q "^PASS images-whole" && echo IMGS-OK'
  EXPECT: IMGS-OK

- [ ] G3: chat widget opens on click and produces a knowledge-base answer to a typed question
  CHECK: sh -c 'python3.14 tests/webapp/probe_chat.py 2>/dev/null | grep -q "^PASS chat-answers" && echo CHAT-OK'
  EXPECT: CHAT-OK

- [ ] G4: language switch changes visible homepage content (RU <-> EN round trip)
  CHECK: sh -c 'python3.14 tests/webapp/probe_i18n.py 2>/dev/null | grep -q "^PASS i18n-switch" && echo I18N-OK'
  EXPECT: I18N-OK

- [ ] G5: conversion pages (apply/consultation flow) all return 200 with their forms present
  CHECK: sh -c 'python3.14 tests/webapp/probe_conversion.py 2>/dev/null | grep -q "^PASS conversion-paths" && echo CONVERSION-OK'
  EXPECT: CONVERSION-OK

- [ ] G6: homepage internal links resolve — sample-crawl finds zero 4xx/5xx targets
  CHECK: sh -c 'python3.14 tests/webapp/probe_links.py 2>/dev/null | grep -q "^PASS links-whole" && echo LINKS-OK'
  EXPECT: LINKS-OK

- [ ] G7: mobile viewport — nav menu opens and exposes the primary navigation links
  CHECK: sh -c 'python3.14 tests/webapp/probe_mobile.py 2>/dev/null | grep -q "^PASS mobile-nav" && echo MOBILE-OK'
  EXPECT: MOBILE-OK

- [ ] G8: every defect found during probing is fixed in the tree (or explicitly waived with reason), fixes committed and pushed
  CHECK: sh -c 'test -f tests/webapp/DEFECTS.md && grep -qE "status: (fixed|waived)" tests/webapp/DEFECTS.md && ! grep -q "status: open" tests/webapp/DEFECTS.md && echo DEFECTS-CLOSED'
  EXPECT: DEFECTS-CLOSED
