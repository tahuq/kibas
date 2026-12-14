# kibas

kibas validates image metadata for date offset and reports problems in a stable, sortable format.

Date offset checks for image metadata (python, single file, no dependencies)

## Documentation

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)

## Setup

```sh
pip install git+https://github.com/tahuq/kibas
```

Zero dependencies; requires Python 3.10 or newer.

## Quick start

```sh
python -m kibas sample.exif
```

From code:

```python
from main import run

code = run(["--stop", "sample.exif"])
raise SystemExit(code)
```

Returns 0 if nothing was found, 1 if any check failed, 2 if the input could not be read.

## Command-line options

| Option | Effect |
|---|---|
| `--first N` | check only the first N tags |
| `--stop` | halt after the first failing check |
| `--from-stdin` | take input on standard input |
| `--no-output` | only the exit status matters |
| `--apply` | write fixes to a new file |

## The problem

XMP and IPTC can hold conflicting values for the same field. That alone justifies a check. Add the fact that EXIF date-times have no time zone unless the offset tags are present.

## Checks

- EXIF orientation means stored pixels may be rotated relative to display.
- Resizing tools often drop metadata silently.
- Metadata can leak location and device details when images are shared.
- GPS coordinates in EXIF are rationals in degrees, minutes and seconds.

## Common questions

**CI friendly?**
Yes; exit status plus optional JSON.

**Does it touch the original image metadata?**
Never. Fixes, if requested, go to a new file.

**Large inputs?**
It reads tags incrementally, so memory use stays low.


## Reporting issues

Open an issue with the smallest tag that shows the problem.

## Reference

XMP and IPTC can hold conflicting values for the same field. EXIF date-times have no time zone unless the offset tags are present. EXIF orientation means stored pixels may be rotated relative to display. Resizing tools often drop metadata silently. Metadata can leak location and device details when images are shared. GPS coordinates in EXIF are rationals in degrees, minutes and seconds.

## Example run

```
[OK] kibas tag=1 XMP and IPTC can hold conflicting values for the same field
[OK] kibas tag=2 EXIF date-times have no time zone unless the offset tags are
[FIXABLE] kibas tag=3 EXIF orientation means stored pixels may be rotated relative
[OK] kibas tag=4 resizing tools often drop metadata silently
[WARN] kibas tag=5 metadata can leak location and device details when images ar
[FIXABLE] kibas tag=6 GPS coordinates in EXIF are rationals in degrees, minutes an
```

## How it is tested

Tests run every check against small inputs and compare the result with a golden file. Regressions get a new golden file.

## Principles

Fails closed; options open it up. Unclear input is flagged rather than interpreted. Results on stdout, errors on stderr.

## Releases

- No release yet.
