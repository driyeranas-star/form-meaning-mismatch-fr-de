"""Generate contextual embeddings and cluster corpus occurrences by lemma."""
from pathlib import Path
import argparse
import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
import umap
import hdbscan

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/processed"
OUT.mkdir(parents=True, exist_ok=True)

def cluster_group(group, model, min_cluster_size, min_samples,
                  n_neighbors, n_components, min_dist):
    texts = group["context"].astype(str).tolist()
    embeddings = model.encode(
        texts, batch_size=32, show_progress_bar=False,
        normalize_embeddings=True
    )
    if len(texts) < max(min_cluster_size * 2, 20):
        labels = np.full(len(texts), -1, dtype=int)
    else:
        n_components = min(n_components, max(2, len(texts) - 2))
        reducer = umap.UMAP(
            n_neighbors=min(n_neighbors, max(2, len(texts) - 1)),
            n_components=n_components,
            min_dist=min_dist,
            metric="cosine",
            random_state=42
        )
        reduced = reducer.fit_transform(embeddings)
        clusterer = hdbscan.HDBSCAN(
            min_cluster_size=min_cluster_size,
            min_samples=min_samples,
            metric="euclidean"
        )
        labels = clusterer.fit_predict(reduced)
    return labels

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--contexts", default=str(ROOT / "data/raw/corpus_contexts.csv"))
    p.add_argument("--model", default="xlm-roberta-base")
    p.add_argument("--min-cluster-size", type=int, default=10)
    p.add_argument("--min-samples", type=int, default=5)
    p.add_argument("--n-neighbors", type=int, default=15)
    p.add_argument("--n-components", type=int, default=10)
    p.add_argument("--min-dist", type=float, default=0.0)
    args = p.parse_args()

    path = Path(args.contexts)
    if not path.exists():
        raise FileNotFoundError(f"Cannot find {path}. Add authorised corpus contexts first.")
    data = pd.read_csv(path).dropna(subset=["lemma", "language", "pos", "context"])
    model = SentenceTransformer(args.model)

    assignments = []
    summary = []
    keys = ["lemma", "language", "pos"]
    for key, group in data.groupby(keys, sort=True):
        group = group.reset_index(drop=True).copy()
        labels = cluster_group(
            group, model, args.min_cluster_size, args.min_samples,
            args.n_neighbors, args.n_components, args.min_dist
        )
        group["cluster_id"] = labels
        assignments.append(group)
        valid = set(labels) - {-1}
        summary.append({
            "lemma": key[0], "language": key[1], "pos": key[2],
            "corpus_senses": len(valid),
            "clustered_occurrences": int((labels != -1).sum()),
            "noise_occurrences": int((labels == -1).sum()),
            "total_occurrences": len(labels),
            "embedding_model": args.model
        })

    pd.concat(assignments, ignore_index=True).to_csv(
        OUT / "cluster_assignments.csv", index=False
    )
    pd.DataFrame(summary).to_csv(
        OUT / "corpus_sense_inventory.csv", index=False
    )
    print(f"Saved results to {OUT}")

if __name__ == "__main__":
    main()
