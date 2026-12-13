# GPM-Scripts
A repository of GMP scripts

## Validate the sample compendium

Run from the repository root with Python 3.9+ and `calibre-debug` on your PATH.

```powershell
python tools/validate_samples.py
```

The [validator](tools/validate_samples.py) reads the GPM blocks directly from the
[sample compendium](GPM%20Agent%20Reference/GPM%20Reference%20Samples.md).
It checks template structure and helper calls, then checks built-in names, aliases
and argument counts against the local function reference. Calibre parses and runs
each template with synthetic metadata and a temporary configuration. No library
is opened. Failed checks and missing test coverage produce a nonzero exit code.

When adding an example, use its heading's slug in [sample_cases.json](tools/sample_cases.json).
Each row starts with a metadata object followed by one expected result string per
code block under that slug, in document order. Use a year for `pubdate`, a list
for `#genre` and `true`, `false` or `null` for `#mybool`.

## License

Custom scripts in `Custom Scripts/` are available under `0BSD`, allowing use, modification, and redistribution without attribution.

`GPM Agent Reference/GPM Grammar Reference.md` and [`GPM Agent Reference/gpm_function_reference_calibre_9_20.md`](./GPM%20Agent%20Reference/gpm_function_reference_calibre_9_20.md) are GPL v3-derived material.

`GPM Agent Reference/GPM Reference Samples.md` contains mixed-origin examples and should also be treated as GPL v3 as distributed.

See [license.md](/workspaces/GPM-Scripts/license.md) for details.
