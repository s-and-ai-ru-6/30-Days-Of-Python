# Applied Lab r27-t055 — Temperature Conversion Module (Day 12)

A teaching-extension activity for **Day 12 - Modules**.
It is an **added activity, not one of the original numbered exercises**, and it does not define an exercise level.

## What it does

Splits temperature conversion into an importable module and a CLI protected by an ``if __name__ == "__main__"`` guard:

- **Importable module**: ``celsius_to_fahrenheit(celsius) -> float`` (and ``fahrenheit_to_celsius``).
- **Module boundary**: importing the module prints nothing and never reads input; all I/O happens only inside the CLI main guard.
- **CLI**: accepts a Celsius value on the command line and prints Fahrenheit.
- **Deterministic fixtures**: ``0°C -> 32°F`` and ``100°C -> 212°F`` (plus ``-40°C -> -40°F`` and ``37°C -> 98.6°F``).

All data is local and only the Python standard library is used.

## Function Signature & Contract

```python
def celsius_to_fahrenheit(celsius: float) -> float:
    ...
```

### Contract Table

| Celsius input | Expected Fahrenheit | Behavior |
|---|---|---|
| `0` | `32.0` | Freezing point of water |
| `100` | `212.0` | Boiling point of water |
| `-40` | `-40.0` | Celsius == Fahrenheit |
| `37` | `98.6` | Approximate body temperature |
| `"not a number"` (CLI) | Exits non-zero | Invalid CLI input rejected |

## Contribution Focus: Time + Storage Injection (module boundary)

This activity demonstrates injecting **time** and **storage** where conversions are used, while keeping the module boundary clean:

1. **Pure conversion**: ``celsius_to_fahrenheit`` is deterministic — identical inputs always produce identical outputs, so two isolated runs agree.
2. **Time injection**: every recorded conversion event carries a UTC timestamp (``recorded_at_utc``).
3. **Storage injection**: conversion events are appended to a local JSON history file (``conversion_history.json``), with an overridable path so tests can use a temporary file.
4. **Module boundary**: no top-level print/input; the CLI (``main``) runs only under ``if __name__ == "__main__"``.

## Run

```sh
# Run the module demo (prints conversions and records to local JSON storage)
python3 12_Day_Modules/applied-labs/r27-t055/example.py

# Run the CLI for a single value
python3 12_Day_Modules/applied-labs/r27-t055/example.py 0
python3 12_Day_Modules/applied-labs/r27-t055/example.py 100

# Run the published automated test suite
python3 -m unittest discover -s 12_Day_Modules/applied-labs/r27-t055 -p "test_*.py"
```

Importing the module produces no output:

```sh
python3 -c "import 12_Day_Modules.applied-labs.r27-t055.example"  # prints nothing
```
