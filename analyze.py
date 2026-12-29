import polars as pl
import matplotlib.pyplot as plt


def join_scores(measurements, scores):
    scores = scores.select(["filename", "score"])
    return measurements.join(scores, on="filename", how="left")


def summarize(joined):
    summary = (
        joined.group_by("score")
        .agg(
            pl.len().alias("n"),
            pl.col("ink_fraction").mean().alias("mean_ink_fraction"),
            pl.col("width").mean().alias("mean_width"),
        )
        .sort("score")
    )
    return summary

def plot_by_score(joined, column, output_path):
    fig, ax = plt.subplots()
    values = []
    for score in range(6):
        s = joined.filter(pl.col("score") == score)[column].drop_nulls().to_list()
        values.append(s)
    ax.boxplot(values, positions=range(6))
    ax.set_xlabel("Score")
    ax.set_ylabel(column)
    fig.savefig(output_path)
    plt.close(fig)

if __name__ == "__main__":
    measurements = pl.read_csv("measurements.csv")
    scores = pl.read_csv("samples/samples.csv")
    joined = join_scores(measurements, scores)

    print("Rows measured:", measurements.height)
    print("Rows after join:", joined.height)
    print("Missing scores:", joined["score"].null_count())
    print(summarize(joined))

    plot_by_score(joined, "ink_fraction", "plots/ink_fraction.png")
    plot_by_score(joined, "width", "plots/width.png")
