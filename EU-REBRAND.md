# EU-REBRAND

## What it does (plain words)

orbital-ledger computes satellite positions in Earth orbit from TLE or OMM element sets, using the SGP4 model. It is a Python wrapper around the official C++ implementation.

## License found

- SPDX id: MIT
- Source: https://github.com/brandon-rhodes/python-sgp4/blob/master/LICENSE
- The original MIT LICENSE file is kept unchanged.

## Changes made

- Rebranded the project name to orbital-ledger in README.
- Added `orbital_period_minutes()` helper in `sgp4/conveniences.py`.
- Added a new test `test_orbital_period_minutes` in `sgp4/tests.py` (passes).

## What was NOT changed

- Core SGP4 propagation code, models, and data files.
- Original LICENSE and author credits.
- Package layout and public API (except the new helper).

## Buyer use case (sector archetype)

Satellite operations and ground-station scheduling for a European Earth-observation constellation.
