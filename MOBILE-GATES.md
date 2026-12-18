# Gates: iPhone-friendly mobile pass for europatheducation.eu

OWNS: index.html, .unlazy/verify-mobile.mjs, MOBILE-GATES.md

Scope: eliminate horizontal overflow at ALL device widths (iPhone 5 320px → 1080p desktop), burger nav for everything under 1280px (phones, tablets, small windows), full nav only where it fits, 16px inputs on touch devices, old-browser CSS/JS fallbacks — with zero regression.

- [x] G1: hamburger button and mobile menu markup exist in index.html
  CHECK: sh -c 'B=$(grep -c "id=\"navBurger\"" index.html); M=$(grep -c "id=\"mobileMenu\"" index.html); L=$(grep -c "mobile-menu-link\|#mobileMenu a" index.html); test "$B" -ge 1 && test "$M" -ge 1 && echo MARKUP-OK'
  EXPECT: MARKUP-OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=e3d755a63ec01a2178fd1ad1795367cdc5ac76b97c5617a4dbe258a7133e651b; exit=0; EXPECT=matched; output-sha256=0cc9521dda589bdf95477fdc808c3634ddec51856e4d935df3f17ba912b68948; output-bytes=10; shell=/bin/sh; cwd=/Users/ricci/europatheducation; path=f6ecbf90e147/21 entries

- [x] G2: mobile CSS rules exist — burger visible <=768px, nav padding reset, addon-grid + reviews-grid responsive fixes, 16px inputs
  CHECK: sh -c 'B=$(grep -c "nav-burger\|navBurger" index.html); A=$(grep -c "addon-grid" index.html); R=$(grep -c "minmax(0" index.html); I=$(grep -c "font-size:16px" index.html); test "$B" -ge 3 && test "$A" -ge 2 && test "$R" -ge 1 && test "$I" -ge 1 && echo CSS-OK'
  EXPECT: CSS-OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=d131f0a682d90bd0695b224c44198c092f0cdecd073b7551114a74a3118c13d2; exit=0; EXPECT=matched; output-sha256=9b9bce3831d2cd513ea34217b271bc9a36e7b0f88275c5fc33e898821c8ba4de; output-bytes=7; shell=/bin/sh; cwd=/Users/ricci/europatheducation; path=f6ecbf90e147/21 entries

- [x] G3: no horizontal overflow at 390x844 (iPhone 14/15)
  CHECK: node .unlazy/verify-mobile.mjs G3
  EXPECT: PASS G3
  EVIDENCE: automatic-evidence=v1; definition-sha256=9222e9e6f7aaf0b72868209f238bc9850ad7aa80aa3a50663457c42ebb4d12e4; exit=0; EXPECT=matched; output-sha256=4da5b3416f7c5bef6045d036554d8d3ba36fc6e8fcebff80af185b6ca6741f7f; output-bytes=72; shell=/bin/sh; cwd=/Users/ricci/europatheducation; path=f6ecbf90e147/21 entries

- [x] G4: no horizontal overflow at 375x667 (iPhone SE)
  CHECK: node .unlazy/verify-mobile.mjs G4
  EXPECT: PASS G4
  EVIDENCE: automatic-evidence=v1; definition-sha256=adc65fc7aeb4eaa051278023d829aff359b013bddd2fab1edb660a9926a40dbb; exit=0; EXPECT=matched; output-sha256=35f8661239c1c83d213e95d38added43fbd5e20220a44d2e3129b3a9662b44f5; output-bytes=72; shell=/bin/sh; cwd=/Users/ricci/europatheducation; path=f6ecbf90e147/21 entries

- [x] G5: mobile menu opens, locks body scroll, links navigate and close it
  CHECK: node .unlazy/verify-mobile.mjs G5
  EXPECT: PASS G5
  EVIDENCE: automatic-evidence=v1; definition-sha256=f58bfe1ebea6bda91648b66c0186aeb09be187f0cbbe83f9d155dacffb940be9; exit=0; EXPECT=matched; output-sha256=8f8c3881b6cc3a3de32e6058eedc60c01997cf0298edcb25be2695cd82f0227d; output-bytes=113; shell=/bin/sh; cwd=/Users/ricci/europatheducation; path=f6ecbf90e147/21 entries

- [x] G6: all inputs/textareas/selects render >=16px on mobile (no iOS zoom)
  CHECK: node .unlazy/verify-mobile.mjs G6
  EXPECT: PASS G6
  EVIDENCE: automatic-evidence=v1; definition-sha256=eabd1653198b77712f04ffe6823d00c50d524fec3ce8604d9d076de4043485aa; exit=0; EXPECT=matched; output-sha256=a7063ffb0d39f836eda73dc80848a54b2762f0769d76829e6213fe8b7f697df3; output-bytes=41; shell=/bin/sh; cwd=/Users/ricci/europatheducation; path=f6ecbf90e147/21 entries

- [x] G7: desktop 1280px regression-free — nav ul visible, burger+menu hidden, no h-scroll
  CHECK: node .unlazy/verify-mobile.mjs G7
  EXPECT: PASS G7
  EVIDENCE: automatic-evidence=v1; definition-sha256=45f7d5d21f9ca0b8894f70c889fdd0b94cccddcee3557454355228e4e9120081; exit=0; EXPECT=matched; output-sha256=6b00096f46808c242ebeb18dc1969947e1304c60a993aaa9198d16d0e7e9498f; output-bytes=81; shell=/bin/sh; cwd=/Users/ricci/europatheducation; path=f6ecbf90e147/21 entries

- [x] G8: no console/page errors on mobile load
  CHECK: node .unlazy/verify-mobile.mjs G8
  EXPECT: PASS G8
  EVIDENCE: automatic-evidence=v1; definition-sha256=d9837dc2afe9b2f1c91246290a74588746696961c03ec7c1c2832ff8adcfd68a; exit=0; EXPECT=matched; output-sha256=5b5e649500843e870f5077c30434f269155912bdf759273e03bd9cba542673f1; output-bytes=43; shell=/bin/sh; cwd=/Users/ricci/europatheducation; path=f6ecbf90e147/21 entries

- [x] G9: consistency agent still green after edits
  CHECK: node .github/scripts/verify-consistency.mjs
  EXPECT: /0 failed/
  EVIDENCE: automatic-evidence=v1; definition-sha256=4ae186cf965348b364726328e2ca49a63c0a556829430b56e20627e6c33ba52c; exit=0; EXPECT=matched; output-sha256=2e049e665e493fa899c8da8b2b4b2301081ce24160cd6630b476e8dabc1e44e5; output-bytes=2403; shell=/bin/sh; cwd=/Users/ricci/europatheducation; path=f6ecbf90e147/21 entries

- [x] G10: full device matrix — 15 viewports from iPhone 5 (320px) to 1080p desktop; no h-overflow and correct nav mode (burger <=1279px, full nav >=1280px)
  CHECK: node .unlazy/verify-mobile.mjs G10
  EXPECT: PASS G10
  EVIDENCE: automatic-evidence=v1; definition-sha256=239f4c85cbbbdfb4401fb845e622e1935526ea38587e89fab3782effc651c531; exit=0; EXPECT=matched; output-sha256=2e75a5de6a794b05821e65e94e5e9d1efd7095abd7f0971cf1545e248425eaad; output-bytes=42; shell=/bin/sh; cwd=/Users/ricci/europatheducation; path=f6ecbf90e147/21 entries
