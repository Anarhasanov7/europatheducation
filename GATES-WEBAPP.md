# Gates: live-site webapp testing pass for europatheducation.eu

OWNS: europatheducation/** (test harness tests/ + any defect fixes found)

Scope: playwright-drive the live site as a real visitor — homepage health, interactive widgets, conversion flow, mobile — fix whatever is broken in the tree, and prove it.

- [x] G1: homepage loads with zero console errors and zero failed requests
  CHECK: sh -c 'python3.14 tests/webapp/probe_homepage.py 2>/dev/null | grep -q "^PASS console-clean" && echo HOME-CLEAN'
  EXPECT: HOME-CLEAN
  EVIDENCE: automatic-evidence=v1; definition-sha256=c2b523c05bd39ba042bbcddaa0287cf700a1217c463c2563645656b67d002874; exit=0; EXPECT=matched; output-sha256=cf41b1624e330f1f89fc462007b5ba9c668056b5dc743a91abb50b103bc209a9; output-bytes=11; shell=/bin/sh; cwd=/Users/ricci/europatheducation; path=f6ecbf90e147/21 entries

- [x] G2: every image on the homepage renders (no broken img, naturalWidth > 0)
  CHECK: sh -c 'python3.14 tests/webapp/probe_homepage.py 2>/dev/null | grep -q "^PASS images-whole" && echo IMGS-OK'
  EXPECT: IMGS-OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=ef21bb9537d26903ceb08e59d167e1b4b375422b0f80529e5207266c996184e1; exit=0; EXPECT=matched; output-sha256=99dc1d5f54a963cf5ef9dedac81802642ac9be18147bb93fe4ffd8289a7b35b0; output-bytes=8; shell=/bin/sh; cwd=/Users/ricci/europatheducation; path=f6ecbf90e147/21 entries

- [x] G3: chat widget opens on click and produces a knowledge-base answer to a typed question
  CHECK: sh -c 'python3.14 tests/webapp/probe_chat.py 2>/dev/null | grep -q "^PASS chat-answers" && echo CHAT-OK'
  EXPECT: CHAT-OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=d4b588e2ec6f133138dd994b2a5ef32bbbf946d41a08d6ca5e082b76def2457c; exit=0; EXPECT=matched; output-sha256=64cb5eadc9f85ec5e28a7610da7b4d0c25da6ea69bb50ac53a3926e5d8a6f42d; output-bytes=8; shell=/bin/sh; cwd=/Users/ricci/europatheducation; path=f6ecbf90e147/21 entries

- [x] G4: language switch changes visible homepage content (RU <-> EN round trip)
  CHECK: sh -c 'python3.14 tests/webapp/probe_i18n.py 2>/dev/null | grep -q "^PASS i18n-switch" && echo I18N-OK'
  EXPECT: I18N-OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=8ed823ec828fb23da783a95cb4b0ec1f9017c6ea0209e8104ffa4ee2cc223243; exit=0; EXPECT=matched; output-sha256=da4373b7600214fba65271cb098a092745c258833179cb83076d8a58bf19fbdb; output-bytes=8; shell=/bin/sh; cwd=/Users/ricci/europatheducation; path=f6ecbf90e147/21 entries

- [x] G5: conversion pages (apply/consultation flow) all return 200 with their forms present
  CHECK: sh -c 'python3.14 tests/webapp/probe_conversion.py 2>/dev/null | grep -q "^PASS conversion-paths" && echo CONVERSION-OK'
  EXPECT: CONVERSION-OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=f2f48598f21f966186da16a5bc4c67027804c85b6fc9f4f5d550d66fa0217e78; exit=0; EXPECT=matched; output-sha256=35906942b92e2007efed7c37d158972103803d70be8bf08dd7667160618679a1; output-bytes=14; shell=/bin/sh; cwd=/Users/ricci/europatheducation; path=f6ecbf90e147/21 entries

- [x] G6: homepage internal links resolve — sample-crawl finds zero 4xx/5xx targets
  CHECK: sh -c 'python3.14 tests/webapp/probe_links.py 2>/dev/null | grep -q "^PASS links-whole" && echo LINKS-OK'
  EXPECT: LINKS-OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=5d341915d99a80444d76fea7f60eecda1713128446ff613b0fd9259393e3ea79; exit=0; EXPECT=matched; output-sha256=52ced7cded14cf7463f927ff1a59da5c6c489945034c44142a23de3e65aea885; output-bytes=9; shell=/bin/sh; cwd=/Users/ricci/europatheducation; path=f6ecbf90e147/21 entries

- [x] G7: mobile viewport — nav menu opens and exposes the primary navigation links
  CHECK: sh -c 'python3.14 tests/webapp/probe_mobile.py 2>/dev/null | grep -q "^PASS mobile-nav" && echo MOBILE-OK'
  EXPECT: MOBILE-OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=adea40548678831c6042d7e5620e8a07949ee37dfe9ea3c9848cde8e7a712fad; exit=0; EXPECT=matched; output-sha256=626b50e3022d5e340850c08c57ff983fa66ebeb6ea617df603925cc2b4149219; output-bytes=10; shell=/bin/sh; cwd=/Users/ricci/europatheducation; path=f6ecbf90e147/21 entries

- [x] G8: every defect found during probing is fixed in the tree (or explicitly waived with reason), fixes committed and pushed
  CHECK: sh -c 'test -f tests/webapp/DEFECTS.md && grep -qE "status: (fixed|waived)" tests/webapp/DEFECTS.md && ! grep -q "status: open" tests/webapp/DEFECTS.md && echo DEFECTS-CLOSED'
  EXPECT: DEFECTS-CLOSED
  EVIDENCE: automatic-evidence=v1; definition-sha256=084926fd63ade9220a2753d6ead208aa540e0af0ed08b1dba01d0924aa8285f9; exit=0; EXPECT=matched; output-sha256=2b152ecb77162d89e05730077bbc0ec32d61be36467dc8b30b2467517b12f3a3; output-bytes=15; shell=/bin/sh; cwd=/Users/ricci/europatheducation; path=f6ecbf90e147/21 entries
