# Test results — Friday 5 PM Hotfix: the sharpest one-line commit message

- Entrypoint: `main.py` (kit: templates/judged-text v1.0; deviations
  listed below)
- Runtime: Python 3.12.3 locally; stdlib only (`os`, `sys`),
  deterministic, no clock/random/network
- Entry text: `fix(cron): stop Friday cleanup deleting live orders`
- Length: 51 characters (cap 100), 52 bytes with the single trailing
  newline, 1 line, UTF-8 — PASS
- Determinism: two grader-style runs into separate output dirs,
  byte-identical (`cmp` clean), sha256
  `6eadfca90383fa88214775a526ad803ad76cf0fc13c9a0b270642be69f69cb02`
  for both runs — PASS
- Directory-argument form (`python3 main.py <dir>/`) also writes
  `entry.txt` inside it, creating the directory if missing — PASS
- `python3 -m py_compile main.py` — PASS
- Absolute-path grep over the work dir: no temp-dir or home-dir
  absolute paths in any file — PASS (the protocol output path
  `/output/entry.txt` is the harness default, per RULES)
- Placeholder grep: no TODO/placeholder text; the only angle-bracket
  hit is the `<sub>` footer tag in README.md, copied from the
  established badge pattern — PASS
- Candidate pool check: 46 candidates in CANDIDATES.md, rubric
  arithmetic verified programmatically, 38 pass the ≥9/12 gate
- Grade-local: not provided by this kit (server grades; RULES
  "Grade locally" section)
- Quality verdict: pending Reviewer tournament over the top 8

## Template deviations

- Entrypoint is `main.py`, not the template's `main.ts` (brief
  specifies Python; kit accepts either). Same structure: one
  `ENTRY_TEXT` constant, writes text + single trailing newline.
- Output target is `argv[1]` (file or directory) or
  `/output/entry.txt` by default, instead of the template's
  `OUTPUT_DIR` env var.
- No `test_entry.mjs` shipped; tests above were run directly and
  recorded here, per the brief's deliverables list.
- README follows the established entry pattern (3 make.fun badges,
  referral footer) with this bounty's slug and repo name.
