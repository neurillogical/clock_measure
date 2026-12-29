# clock_measure

## Goal
A command-line tool that measures visual features of clock drawings and compares them with existing scores.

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


