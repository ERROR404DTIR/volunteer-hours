# volunteer-hours

Calculate volunteer service hours with break deductions and per-person totals.

![Workflow](assets/flow.svg)

## Run

Python 3.9+; standard library only.

```bash
python3 main.py sample.csv
python3 main.py sample.csv --output report.json
python3 -m unittest discover -s tests -v
```

Required CSV columns: `volunteer,date,start,end,break_min`.

```csv
volunteer,date,start,end,break_min
Ari,2026-10-01,09:00,12:00,15
```

The input is read-only. Invalid dates, values or required columns produce a clear error and non-zero exit status. Reports are JSON.

## Layout

- `main.py` — CLI and domain logic
- `tests/test_main.py` — regression test
- `sample.csv` — example input
- `assets/flow.svg` — workflow illustration

MIT licensed. Contributions with focused tests are welcome.
