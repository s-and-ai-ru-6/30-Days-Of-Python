# Applied lab R27-T035: installable word-count package

> Added activity for [Day 29](../../29_building_API.md). It is not one of the original numbered exercises.

A tiny installable package. `example.count_words(text)` counts whitespace-separated words, and the `wordcount` command line tool exposes it.

## Contract

| Input | Expected output | Exit code |
| --- | --- | --- |
| `wordcount a b a` | `3` | 0 |
| `wordcount "a b a"` | `3` | 0 |
| `wordcount --help` (run from any directory) | usage text | 0 |

The command reads from the text arguments, from `--file PATH`, or from stdin when given neither.

## Install and run

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install 29_Day_Building_API/applied-labs/r27-t035
cd /tmp
wordcount a b a      # prints 3
wordcount --help
```

## Injection and fixtures

`main(argv, read=..., stdin=..., stdout=...)` takes its storage (the file reader), stdin and stdout as parameters. The tests swap these for in-memory fakes. The lab uses no time, events or network, so nothing else is injected.

`fixtures.json` lists every input with its expected count. The tests check each case three ways:

1. Calling `count_words` directly.
2. Calling `main` with an in-memory file store.
3. Running `example.py` twice, each time in fresh `python -I` processes inside a throwaway directory. The test asserts that the two runs give identical results and that both match the fixture.

A last test installs the package into a temporary venv, then runs the installed `wordcount` from a different directory.

## Test

```sh
python3 -m unittest discover -s 29_Day_Building_API/applied-labs/r27-t035 -p "test_*.py"
```

If a fixture value is wrong, the command exits nonzero. The install test skips itself if `pip install` cannot run, for example when offline.
