# FormLine

A small, transparent football match prediction tool in Python.

It estimates home win, draw and away win probabilities from past results,
using a Poisson goals model. It is at an early stage.

## Run it

Needs Python 3. No extra packages.

    python formline.py matches.csv "Lions" "Eagles"

`matches.csv` holds made-up sample data. Replace it with real results
using the same column names.

## Planned

- Weight recent form more heavily
- Test accuracy against past matches
- Add tests

Predictions are estimates, not betting advice.

## Contributing

Issues and pull requests are welcome.
