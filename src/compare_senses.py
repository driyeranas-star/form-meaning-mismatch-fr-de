"""Join dictionary sense counts with corpus cluster counts."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "data/raw/dictionary_inventory.csv"
C = ROOT / "data/processed/corpus_sense_inventory.csv"
OUT = ROOT / "results"
OUT.mkdir(exist_ok=True)

def classify(x):
    if pd.isna(x):
        return "insufficient corpus evidence"
    if x > 0:
        return "candidate underrepresentation"
    if x < 0:
        return "more dictionary senses than observed corpus clusters"
    return "numerical agreement"

def main():
    if not D.exists() or not C.exists():
        raise FileNotFoundError("Run data preparation and clustering before comparison.")
    d = pd.read_csv(D)
    d = d[d["dictionary_senses"] >= 2].copy()
    c = pd.read_csv(C)
    keys = ["lemma", "language", "pos"]
    r = d.merge(c, on=keys, how="left", validate="one_to_one")
    r["mismatch"] = r["corpus_senses"] - r["dictionary_senses"]
    r["classification"] = r["mismatch"].apply(classify)
    r["underrepresentation_flag"] = r["mismatch"] > 0
    r.to_csv(OUT / "lexicographic_mismatch_results.csv", index=False)
    print(r.head(10).to_string(index=False))

if __name__ == "__main__":
    main()
