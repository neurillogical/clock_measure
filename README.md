# Clock Measure

A command-line tool that measures visual features of clock drawings and
compares them with existing scores.

## Setup

Requires [uv](https://docs.astral.sh/uv/).

```
git clone https://github.com/neurillogical/clock-measure.git
cd clock-measure
uv sync
```

## Usage

```
uv run main.py samples --scores samples/samples.csv --output results
```

`--scores` is optional. Without it, the tool only measures the images.
`--output` defaults to `results`.

## Output

| File | Contents |
|---|---|
| `measurements.csv` | One row per image |
| `ink_fraction.png` | Ink amount by score (needs `--scores`) |
| `width.png` | Drawing width by score (needs `--scores`) |

## Measurements

| Column | Meaning |
|---|---|
| `ink_fraction` | Share of the image that is ink, from 0 to 1 |
| `width`, `height` | Size in pixels of the box around all the ink |
| `offset_x`, `offset_y` | Pixels from the image center to the box center |

Blank images get an `ink_fraction` of 0 and empty values for the rest.

## Using your own images

Supports PNG, JPEG and TIFF. The scores CSV needs a `filename` column that
matches each image name exactly, including the extension, and a `score`
column with whole numbers from 0 to 5.

## Tests

```
uv run pytest
```
## Sample data

The images in `samples/` are computer-generated, not real patient drawings.
Each one is a complete clock set to 11:10. Only the size and position change.

`samples/samples.csv` lists the settings used to draw each clock:

| Column | Meaning |
|---|---|
| `filename` | Image file in `samples/` |
| `radius` | Clock radius in pixels |
| `offset_x` | Pixels right (+) or left (-) of the image center |
| `offset_y` | Pixels down (+) or up (-) from the image center |
| `score` | Placeholder from 0 to 5 |

The radius and offsets are known exactly, so they can be used to check
the measurement code.

**The scores are placeholders with no clinical meaning.** They don't follow
any clock drawing scoring system, and are only there to test joining scores
to images and plotting the results.

To recreate the samples:

    uv run generate.py

## Limitations

This tool is a learning project, not a diagnostic or clinical scoring tool.
It measures simple visual properties of a drawing. It does not check whether
the numbers or hands are correct, which is a large part of how clock drawings
are scored in practice.

## What's the point?

I have a master's in clinical psychology with an interest in identifying ways that we can improve on our current assessment methodologies. One way to do this could through automated scoring protocols on complex tasks such as clock drawing. This script is just a proof of concept to show what measurements we can and can't capture using basic functions and packages. It serves as a baselne for more advanced projects that would likely involve computer vision and machine learning.
