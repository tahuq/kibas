# kibas

kibas is a TypeScript utility that inspects measured quantities for temp offset issues and returns a precise exit code.

kibas - temp offset for measured quantities, in TypeScript

## More docs

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)

## Getting it

```sh
npm install github:tahuq/kibas
```

Single file, standard library only. Works on Node 20 or newer.

## Running it

```sh
npx kibas sample.units
```

From code:

```ts
import { run } from "./index";

process.exitCode = run(["--format ndjson", "sample.units"]);
```

Exit codes: 0 clean, 1 findings, 2 unreadable input.

## Flags

| Option | Effect |
|---|---|
| `--limit N` | inspect at most N quantitys |
| `--fail-fast` | stop at the first finding |
| `--format ndjson` | one JSON object per finding |
| `--write` | save a repaired copy as <input>.fixed |

## Motivation

The short version: the abbreviation m can mean metre or minute depending on context. Also, Fahrenheit-Celsius conversion has an offset, so ratios do not survive it.

## What it catches

- US customary and imperial gallons differ by about 20 percent.
- Floating-point rounding makes repeated unit conversion drift.
- KB means 1000 bytes and KiB means 1024, and tools mix them freely.
- Dimensionless ratios still need a stated base to compare.

## Questions

**Will it modify my measured quantities?**
No. `--write` creates a separate file and leaves the original alone.

**How big can inputs be?**
Inputs are processed quantity by quantity, so size is bounded by disk, not memory.

**Why one file?**
So it can be vendored into a repo and reviewed in a few minutes.

**Is the ordering deterministic?**
Findings are ordered by position, then by rule name.


## Helping out

If it mis-reports something, attach the input; that is all I need.

## Notes on measured quantities

The abbreviation m can mean metre or minute depending on context. Fahrenheit-Celsius conversion has an offset, so ratios do not survive it. US customary and imperial gallons differ by about 20 percent. Floating-point rounding makes repeated unit conversion drift. KB means 1000 bytes and KiB means 1024, and tools mix them freely. Dimensionless ratios still need a stated base to compare.

## Sample output

```
kibas [note] quantity #1: the abbreviation m can mean metre or minute depending on con
kibas [note] quantity #2: Fahrenheit-Celsius conversion has an offset, so ratios do no
kibas [repair] quantity #3: US customary and imperial gallons differ by about 20 percent
kibas [pass] quantity #4: floating-point rounding makes repeated unit conversion drift
kibas [repair] quantity #5: kB means 1000 bytes and KiB means 1024, and tools mix them f
kibas [note] quantity #6: dimensionless ratios still need a stated base to compare
kibas [note] quantity #7: the abbreviation m can mean metre or minute depending on con
```

## Tests

Each rule has a fixture under tests/ and an expected report; the runner diffs them exactly. A fixed bug gets a new fixture.

## Choices made

Output is ordered and reproducible. Ambiguity is reported, never guessed. Strict by default, with flags to loosen.

## History

- v0.1.0: initial tagged release.
