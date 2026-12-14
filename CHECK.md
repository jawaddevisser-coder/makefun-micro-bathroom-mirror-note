# Check

Local grader-style test, 14 Dec 2026:

- Copied the entry to a temporary directory; set every file read-only (0444)
  and every folder read-only (0555).
- Ran it twice as user `nobody` from `cwd=/` with
  `python3 -P -s <entry>/main.py` and `MAKEFUN_OUTPUT_DIR` pointing at a
  writable output directory, both runs writing to the same `entry.txt`.
- Run 1: exit 0. Run 2: exit 0.
- Both outputs byte-identical:
  sha256 `7ac2db30d4fbe5b2d99cb8ac808da1c81fbd5cf5608dd37bd76827905b9bfb15`.
- Output content, exactly:

  ```
  Saved you the last slice of cake (behind the lettuce). Brush first — I believe in you, and also in dentists.
  ```

- Line length: 108 characters (109 including the trailing newline, 111 bytes
  UTF-8) — inside the 1-140 character gate.
- `.makefun/freshness.json`: 287 bytes, drand quicknet round 34804137
  (competition opened 2026-12-13T11:23:13Z, so the round is after opening).
