import argparse
import polars as pl
from pathlib import Path
from measure import measure_folder
from analyze import join_scores, summarize, plot_by_score


def main():
    parser = argparse.ArgumentParser(
        description="Measure clock drawings and compare them with scores."
    )
    parser.add_argument("folder", help="folder of clock images")
    parser.add_argument("--scores", help="CSV with filename and score columns")
    parser.add_argument("--output", default="results", help="where to save results")
    args = parser.parse_args()

    if not Path(args.folder).is_dir():
        parser.error(f"folder not found: {args.folder}")

    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)

    measurements = measure_folder(args.folder)
    if measurements.is_empty():
        parser.error(f"no images found in: {args.folder}")
    measurements.write_csv(output / "measurements.csv")

    if args.scores:
        joined = join_scores(measurements, pl.read_csv(args.scores))

        print("Rows measured:", measurements.height)
        print("Rows after join:", joined.height)
        print("Missing scores:", joined["score"].null_count())
        print(summarize(joined))

        plot_by_score(joined, "ink_fraction", output / "ink_fraction.png")
        plot_by_score(joined, "width", output / "width.png")


if __name__ == "__main__":
    main()