# Design-system validation

Checked locally on 2026-12-03 with Python 3.12.3.

## Automated checks

- `python3 check.py`: five helper tests passed; all 15 generated pages passed reproducibility, generated-file freshness, basic HTML nesting, H1 count, local-file and local-anchor checks.
- `git diff --check`: passed.
- `ctxcheck --commit` and `ctxcheck --remote origin`: passed after classifying this exact repository as DSG, including its Git identity and SSH alias.
- Participate's helper migration produces byte-identical generated HTML to the original page. Sponsors changes only markup whitespace; original content and link destinations are preserved.

## Browser checks

Shared Chromium preview loaded Partners, Sponsors, Participate and the component reference. At observed widths of 889px and 271px, all four had no document-level horizontal overflow. Initial 1280px Partners layout and subsequent 390px layout were also measured; sponsor cards stacked at 390px. Narrow-page screenshots were inspected for the opening content of all four pages. The existing brand typography, dark page headers, cards and cyan accents remained visible.

On Partners, programmatically focusing the skip link showed its visible outline. This is a focus-style smoke check, not a complete keyboard traversal. Preview viewport changes were asynchronous and the reported CSS widths did not always equal the requested sizes; use measured widths above rather than treating this as device emulation.

## Remaining acceptance work

Full-page visual inspection, actual keyboard menu traversal, short-height dropdown scrolling, stress-testing longer organization names, zoom, full contrast analysis and cross-browser checks remain outstanding. No claim of accessibility certification is made. These remain part of issue #96; implementation of offline verification and CI is ready for review, but that issue should stay open until the remaining acceptance work is done.
