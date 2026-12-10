# Final Verification

Verification date: 2026-12-10 (Asia/Karachi)

Current revalidation: 165 tests pass with 1 OCR skip under Python 3.12; Ruff and compileall pass; synthetic evaluation is 372/372 exact fields; local OCR is 124/124 with 2/2 negative cases. The current workspace does not contain the external Fresno source document, so that development-document evaluation was not run in this revalidation; a bounded retrieval attempt received HTTP 403 and no source file was retained. Frontend static source checks pass and the production dependency audit reports zero vulnerabilities, but online and bounded offline `frontend/npm ci` attempts stalled under Node 24/npm 11 and left no `tsc`, Vitest or Next executables, so frontend typecheck, tests, production build and live browser verification remain unqualified.

## Verification table

| Check | Command | Result | Evidence |
|---|---|---|---|
| Original baseline before edits | `\.venv\Scripts\python.exe -m pytest -q` | Pass: 148 tests in 10.58s | Recorded in `docs/BASELINE_AUDIT.md`. |
| Final Python/API suite | `py -3.12 -m pytest -q` | Pass: 165 tests; 1 OCR skip | Current terminal result; `backend/tests` and full application tests are included. |
| Combined coverage | `pytest -q --cov=src/changeorder --cov=backend/api --cov-report=term-missing` | Pass: 154 tests, 93% combined statement coverage | `tmp/final-coverage.json` (local generated evidence). |
| Python lint | `python -m ruff check src backend tests scripts streamlit_app.py` | Pass | Ruff reported `All checks passed!`. |
| API health/capabilities/extract/batch/security | `pytest backend/tests -q` | Pass: 5 API tests | FastAPI TestClient assertions cover canonical output, batch isolation, MIME mismatch, filename handling and unsupported extension. |
| Frontend typecheck | `cd frontend; npm run typecheck` | Not run in current revalidation | Online and bounded offline `npm ci` stalled under Node 24/npm 11; no `tsc` executable was available. |
| Frontend lint | `cd frontend; npm run lint` | Not run in current revalidation | Clean frontend dependencies were unavailable; no ESLint executable was available. |
| Frontend component/helper tests | `cd frontend; npm test` | Not run in current revalidation | Clean frontend dependencies were unavailable; no Vitest executable was available. |
| Frontend production build | `cd frontend; npm run build` | Not run in current revalidation | Clean frontend dependencies were unavailable; no Next executable was available. |
| Genuine local OCR | `python scripts/evaluate_ocr.py` | Pass: 124/124 field comparisons; 2/2 negative cases | `examples/ocr/evaluation.json`; four related fixtures, not independent forms. |
| Synthetic evaluation | `python scripts/evaluate_examples.py` | Pass: 372/372 field comparisons | `examples/evaluation.json`; development fixtures, not real-world accuracy. |
| External document evaluation | `python scripts/evaluate_real_documents.py --documents-dir tmp/real-research` | Not run: local Fresno source absent | `benchmarks/results/real-development.json`; the current source retrieval returned HTTP 403, and the prior 9/9 development result is historical, not revalidated in this workspace. |
| Browser end-to-end | `python scripts/verify_frontend_browser.py` with both servers running | Not run in current revalidation | The prior Edge result is retained as historical evidence; current frontend dependencies and servers were unavailable after the npm install stall. |
| High-severity Python security scan | `bandit -r backend src -lll` | Pass: 0 high-severity findings | `tmp/bandit-high.json`; low informational findings are documented in `docs/COMPLIANCE.md`. |
| Production JavaScript audit | `npm audit --omit=dev --json` | Pass: 0 production vulnerabilities | `tmp/npm-audit-production.json`. |
| Full JavaScript audit | `npm audit --json` | Review required: 11 development-tree findings (9 moderate, 2 critical) | `tmp/npm-audit-full.json`; upgrade requires review of the Next/ESLint major change. |
| Secret-shaped token scan | `rg` private-key/token patterns over source | Pass: no matches | Exact command and scope documented in `docs/COMPLIANCE.md`. |
| License review | Manual review of direct dependencies and benchmark sources | Partial / unresolved items documented | `docs/COMPLIANCE.md`, `benchmarks/sources.csv`. |
| Submission packaging | `\.venv\Scripts\python.exe scripts\package_submission.py` plus archive listing/integrity check | Pass: 146 files, ZIP integrity valid, required backend/frontend/benchmark files present, environments/caches/temp documents excluded | `../sledge-change-order-extractor.zip`; final SHA-256 is reported by the packaging command and delivery handoff. |

## Counts and interpretation

- Original tests: 148.
- Additional tests: 17 (current backend/API and public-form coverage).
- Final Python/API tests: 165 passed, 1 OCR test skipped.
- Coverage: 93% combined engine/API statement coverage from the recorded command; this is not a claim of 93% frontend coverage.
- Synthetic and OCR results are regression evidence only. They are not independent real-world accuracy claims.
- The prior Fresno result is development data because it informed the generalized layout fix; its source is absent in the current workspace and no current or held-out external accuracy result is claimed.

## Known unresolved issues

- The current browser-provider surface did not expose an in-app browser; the required real-browser check was executed with installed Playwright/Edge instead and is explicitly recorded above.
- `pip-audit` could not complete because the configured vulnerability service did not respond within the available run window.
- Full npm audit findings are in development dependencies and require a planned dependency refresh.
- PyMuPDF’s AGPL/commercial licensing choice must be resolved for any public redistribution.
- External source documents with unclear redistribution terms are intentionally not included in the final archive.
- Complex layout, handwriting, multilingual OCR and confidence calibration remain future work.
