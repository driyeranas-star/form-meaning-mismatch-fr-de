from pathlib import Path
import pandas as pd
import sys

ROOT = Path(__file__).resolve().parents[1]
DICT = ROOT / "data/raw/dictionary_inventory.csv"
CONTEXTS = ROOT / "data/raw/corpus_contexts.csv"

def main():
    if not DICT.exists():
        print(f"Missing {DICT}. Copy dictionary_inventory_template.csv to dictionary_inventory.csv and populate it.")
        sys.exit(1)
    d = pd.read_csv(DICT)
    required = {"lemma", "language", "pos", "dictionary_senses", "dictionary_source"}
    missing = required - set(d.columns)
    if missing:
        raise ValueError(f"Dictionary file missing columns: {sorted(missing)}")
    if not set(d["language"].dropna()).issubset({"FR", "DE"}):
        raise ValueError("language must contain only FR or DE.")
    d["dictionary_senses"] = pd.to_numeric(d["dictionary_senses"], errors="raise")
    d = d[d["dictionary_senses"] >= 2].copy()
    if d.duplicated(["lemma", "language", "pos"]).any():
        print("WARNING: duplicate lemma-language-POS rows found; resolve before analysis.")
    print(f"Valid polysemous dictionary entries: {len(d)}")
    if CONTEXTS.exists():
        c = pd.read_csv(CONTEXTS)
        req = {"lemma", "language", "pos", "context", "corpus"}
        miss = req - set(c.columns)
        if miss:
            raise ValueError(f"Corpus file missing columns: {sorted(miss)}")
        print(f"Corpus contexts: {len(c)}")
        print("Contexts per language:")
        print(c.groupby("language").size().to_string())
    else:
        print(f"No corpus contexts file yet. Expected: {CONTEXTS}")

if __name__ == "__main__":
    main()
