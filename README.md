# marker-chapters

Turn a Premiere Pro marker export into YouTube chapter timestamps. Zero dependencies, Python 3.9+.

Editors drop markers on the timeline for sections of a video, then retype them by hand into the YouTube description. This does it in one command.

## Install

```bash
pip install git+https://github.com/rajveer-14/marker-chapters
```

## Use

Export markers from the Markers panel (CSV or tab-separated, with a header row), then:

```bash
marker-chapters markers.csv --fps 24
```

```
0:00 Hook
1:05 Main idea
```

Options: `--fps` (timeline frame rate, default 25), `--no-intro` (skip the automatic `0:00 Intro` line; YouTube requires the first chapter at 0:00), `-` as the file reads stdin.

## Notes

- Input needs a name column (`Marker Name` or `Name`) and a start column (`In`, `Start`, or `Marker In`). Delimiter is auto-detected.
- Timecodes may use `:`, `;` or `.` before the frame count. Frame counts are converted with `--fps`; output is floored to whole seconds.
- Export layouts differ between Premiere versions. If yours doesn't parse, open an issue with a sample (header row plus two lines).

## Develop

```bash
PYTHONPATH=src python -m unittest discover tests
```

See [CONTRIBUTING.md](CONTRIBUTING.md). Licensed under MIT.
