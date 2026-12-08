"""Descriptive statistics, language comparisons, correlations, and figures."""
from pathlib import Path
import pandas as pd
import numpy as np
from scipy.stats import pearsonr, spearmanr, ttest_ind, mannwhitneyu
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "results/lexicographic_mismatch_results.csv"
OUT = ROOT / "results"
OUT.mkdir(exist_ok=True)

def safe_corr(fn, x, y):
    x, y = pd.Series(x).dropna(), pd.Series(y).dropna()
    aligned = pd.concat([x, y], axis=1).dropna()
    if len(aligned) < 3 or aligned.iloc[:,0].nunique() < 2 or aligned.iloc[:,1].nunique() < 2:
        return "Not calculable: insufficient observations or variance"
    return fn(aligned.iloc[:,0], aligned.iloc[:,1])

def main():
    if not INPUT.exists():
        raise FileNotFoundError("Run compare_senses.py first.")
    df = pd.read_csv(INPUT)
    df = df.dropna(subset=["dictionary_senses", "corpus_senses"]).copy()
    if df.empty:
        raise ValueError("No complete records available for analysis.")

    stats = df.groupby("language").agg(
        n_words=("lemma", "count"),
        mean_dictionary_senses=("dictionary_senses", "mean"),
        mean_corpus_senses=("corpus_senses", "mean"),
        mean_mismatch=("mismatch", "mean"),
        median_mismatch=("mismatch", "median"),
        sd_mismatch=("mismatch", "std"),
        underrepresentation_rate=("underrepresentation_flag", "mean")
    ).reset_index()
    stats["underrepresentation_rate"] *= 100
    stats.to_csv(OUT / "descriptive_statistics.csv", index=False)

    p = safe_corr(pearsonr, df["dictionary_senses"], df["corpus_senses"])
    s = safe_corr(spearmanr, df["dictionary_senses"], df["corpus_senses"])
    (OUT / "correlation_results.txt").write_text(
        f"Pearson: {p}\nSpearman: {s}\n", encoding="utf-8"
    )

    fr = df.loc[df.language == "FR", "mismatch"].dropna()
    de = df.loc[df.language == "DE", "mismatch"].dropna()
    lines = []
    if len(fr) >= 2 and len(de) >= 2:
        lines.append(f"Welch t-test: {ttest_ind(fr, de, equal_var=False)}")
        lines.append(f"Mann-Whitney U: {mannwhitneyu(fr, de, alternative='two-sided')}")
    else:
        lines.append("Language comparison not calculated: need at least two observations per language.")
    (OUT / "language_comparison.txt").write_text("\n".join(lines), encoding="utf-8")

    # Histogram
    plt.figure()
    plt.hist(df["mismatch"], bins="auto")
    plt.xlabel("Mismatch (validated corpus clusters - dictionary senses)")
    plt.ylabel("Number of lexical entries")
    plt.title("Distribution of lexicographic mismatch scores")
    plt.tight_layout()
    plt.savefig(OUT / "mismatch_histogram.png", dpi=200)
    plt.close()

    # Scatterplot
    plt.figure()
    for lang, group in df.groupby("language"):
        plt.scatter(group["dictionary_senses"], group["corpus_senses"], label=lang, alpha=.7)
    plt.xlabel("Dictionary senses")
    plt.ylabel("Corpus clusters (candidate senses)")
    plt.title("Dictionary sense counts vs corpus cluster counts")
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUT / "dictionary_vs_corpus_scatter.png", dpi=200)
    plt.close()

    # Language distribution
    plt.figure()
    data = [df.loc[df.language == lang, "mismatch"].dropna() for lang in ["FR", "DE"]]
    plt.boxplot(data, labels=["FR", "DE"])
    plt.ylabel("Mismatch score")
    plt.title("Mismatch distribution by language")
    plt.tight_layout()
    plt.savefig(OUT / "mismatch_by_language.png", dpi=200)
    plt.close()

    # Top candidates
    top = df[df["mismatch"] > 0].sort_values("mismatch", ascending=False).head(50)
    if not top.empty:
        plt.figure(figsize=(10, max(6, len(top) * .22)))
        labels = top["lemma"] + " (" + top["language"] + ")"
        plt.barh(labels.iloc[::-1], top["mismatch"].iloc[::-1])
        plt.xlabel("Positive mismatch score")
        plt.title("Top 50 candidate underrepresentation cases")
        plt.tight_layout()
        plt.savefig(OUT / "top_50_candidates.png", dpi=200)
        plt.close()

    print(stats.to_string(index=False))
    print(f"Analysis files saved in {OUT}")

if __name__ == "__main__":
    main()
