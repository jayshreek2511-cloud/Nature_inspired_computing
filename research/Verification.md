# WOA and GWO coursework verification

The 32-page A4 PDF was exported from the editable document using Microsoft Word 16. All pages were reviewed in a rendered overview. The cover has no footer. The two front pages use i and ii, followed by pages 1–29. All 12 chapter starts and the unnumbered References page agree with the contents table. The document contains 23 editable tables. The old cover supplied the team details and logo. Actual milestone dates were unavailable and remain unrecorded.

## Evidence

- baseline.csv contains 240 serial runs. Each pair used identical starting arrays, seeds 42–71 and 15,030 measured evaluations per method. All 60 archived Rosenbrock endpoints agreed within numerical tolerance.
- sensitivity.csv contains 1,200 additional runs using eight workers. Use these for fitness comparisons only. The two history files include generation zero through 500. The final and best columns were checked against the last and minimum history values in all 1,440 runs.
- summary.csv contains 48 groups. tests.csv contains exact paired signed-rank tests with Holm adjustment. Negative effects favour GWO. The Wwins and Gwins columns count smaller returned values.
- The dashboard was run locally in Chrome. The two animation tabs, settings, Sphere results and convergence view were captured at double resolution. The dashboard's separate Sphere session reproduces the baseline means. Its fixed-order times are excluded from the report analysis. The two standalone demonstration sites were left unchanged and were not separately browser-tested.

## Changes and reproduction

The original project files outside research are unchanged. Only the working copy under project was used. The two optimizers and four objective functions are unchanged. comparison.py now computes mean running minima, reports sample SD, colours the boxes and uses zero-compatible scaling and updated Matplotlib labels. dashboard.py formats the summary compactly with scientific notation. The report analysis scripts add counters, validation, paired timing, sensitivity checks, statistics and figures. No tuning or extra benchmark library was introduced.

Use Python 3.12 with NumPy 2.5.4, pandas 3.1.1, SciPy 1.18.1, Matplotlib 3.11.2 and Streamlit 1.68.0. For regeneration use a separate copy because new runs replace timings. Run run.py, stats.py, plots.py and flow.py in that order. capture.py uses Playwright and installed Chrome. report.py uses python-docx and Matplotlib with the supplied images and generates the Gantt chart. render.py uses pywin32 and Word on Windows. verify.py uses PyMuPDF and python-docx. To inspect the existing deliverables, run only verify.py. Project results inside project/results are dashboard outputs. The root CSV files are the report evidence.
