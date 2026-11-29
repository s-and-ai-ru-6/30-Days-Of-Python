# Applied Lab R27-T060: HTTP Contract — Regression-Focused Lab

## Overview
This added activity extends Day 28 (API / HTTP contracts) by implementing a local `/items` endpoint backed by an injected in-memory store.

## HTTP Contract & Regression Focus
- `POST /items` with valid JSON (`{"name": "..."}`) -> `201` Created.
- `GET /items` -> `200` OK listing stored items.
- `POST /items` with malformed JSON -> `400` Bad Request.
- Unsupported HTTP methods (e.g., `DELETE /items`) -> `405` Method Not Allowed.
- **Regression Check:** Mutating the decisive status condition (`CREATED_STATUS = 200`) violates the `201` contract while the unmutated implementation passes.

## Run & Test
```bash
python3 28_Day_API/applied-labs/r27-t060/example.py
python3 -m unittest discover -s 28_Day_API/applied-labs/r27-t060 -p "test_*.py"
```
