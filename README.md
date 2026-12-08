# Automatic Detection of Form–Meaning Mismatches in French and German Dictionaries

**A reproducible corpus-based lexicographic coverage study using TLFi and DWDS as authoritative dictionary baselines.**

## Project status

This repository provides a reproducible research pipeline, data schemas, analysis scripts, and documentation. **It does not contain a completed large-scale empirical extraction from TLFi, DWDS, Frantext, DWDS Corpus, DeReKo, or Sketch Engine.** Corpus and dictionary results must be populated from sources that the researcher is authorised to access. The example data are explicitly synthetic and are only for testing the pipeline.

The project is a **lexicographic coverage study**, not a dictionary quality ranking. Corpus clusters are treated as candidates for expert review; they are not automatically counted as new dictionary senses.

## Research question

Which polysemous French and German lexical entries show corpus-attested semantic patterns that may not be explicitly represented in the corresponding authoritative dictionary sense inventory?

## Research design

1. Build a lexical inventory from TLFi (French) and DWDS (German).
2. Retain entries with at least two dictionary senses.
3. Retrieve contextual corpus examples for each lemma.
4. Generate contextual embeddings and cluster occurrences.
5. Validate clusters against dictionary sense descriptions.
6. Calculate numerical discrepancies and semantic alignment.
7. Compare languages and semantic domains using appropriate statistics.

## Important operational distinction

The initial score is:

`mismatch = validated_corpus_senses - dictionary_senses`

A positive score is a **candidate underrepresentation signal**, not proof of a dictionary omission. Equal counts do not guarantee that the same meanings are represented. A negative score may reflect corpus sampling, rare senses, genre imbalance, or different sense granularity.

## Repository layout

```text
.
├── data/
│   ├── raw/                 # Add authorised dictionary/corpus exports here
│   └── processed/           # Generated intermediate data
├── results/                 # Tables, statistics, and plots
├── src/
│   ├── validate_data.py
│   ├── cluster_contexts.py
│   ├── compare_senses.py
│   └── analyse_results.py
├── notebooks/               # Optional exploratory notebooks
├── requirements.txt
├── config.example.yaml
└── CITATION.cff
```

## Data schemas

### `data/raw/dictionary_inventory.csv`

Required columns:

| Column | Description |
|---|---|
| `lemma` | Dictionary headword |
| `language` | `FR` or `DE` |
| `pos` | Part of speech |
| `dictionary_senses` | Number of senses under the documented counting protocol |
| `dictionary_source` | `TLFi` or `DWDS` |
| `sense_descriptions` | Sense descriptions, separated by ` || ` |
| `source_url` | Entry URL |
| `extraction_date` | ISO date |

Only entries with `dictionary_senses >= 2` are included in the main analysis.

### `data/raw/corpus_contexts.csv`

Required columns:

| Column | Description |
|---|---|
| `lemma` | Target lemma |
| `language` | `FR` or `DE` |
| `pos` | Part of speech |
| `context` | Full sentence or sufficient context |
| `corpus` | Corpus name |
| `document_id` | Stable, non-personal document identifier |
| `document_date` | Year/date where available |
| `genre` | Genre/register where available |

Do not commit copyrighted corpus texts or restricted dictionary dumps. Where licensing prohibits redistribution, publish scripts, metadata, aggregate results, and instructions for authorised local data access instead.

### `data/processed/corpus_sense_inventory.csv`

Produced by `src/cluster_contexts.py`. Contains:
`lemma, language, pos, corpus_senses, clustered_occurrences, noise_occurrences`.

### `data/processed/cluster_assignments.csv`

Contains each occurrence and its assigned cluster label. `-1` denotes noise.

## Quick start

Python 3.10+ is recommended.

```bash
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows PowerShell:
# .venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

1. Copy `config.example.yaml` to `config.yaml` and adjust settings.
2. Add your permitted dictionary inventory to `data/raw/dictionary_inventory.csv`.
3. Add corpus contexts to `data/raw/corpus_contexts.csv`.
4. Run:

```bash
python src/validate_data.py
python src/cluster_contexts.py --contexts data/raw/corpus_contexts.csv
python src/compare_senses.py
python src/analyse_results.py
```

The embedding model is downloaded by Hugging Face on first run. For reproducibility, record the exact model identifier and package versions used.

## Methodological recommendations

- Use a documented and consistent sense-counting protocol for each dictionary.
- Preserve original sense hierarchy and sub-sense distinctions; do not silently flatten them.
- Sample occurrences across genres and time periods where possible.
- Set minimum occurrence thresholds and report excluded lemmas.
- Tune clustering parameters on a manually annotated development sample.
- Evaluate clustering stability and semantic coherence.
- Have human annotators inspect candidate clusters and compare them with dictionary definitions.
- Distinguish polysemy, homonymy, named entities, idiomatic uses, metonymy, and domain-specific senses.
- Compare language results cautiously because dictionaries, corpora, and sense-granularity conventions differ.

## Limitations

1. Contextual clusters are not equivalent to lexical senses.
2. Cluster counts depend on sampling, model choice, dimensionality reduction, and clustering parameters.
3. Dictionary sense counts are not directly comparable unless sense granularity is operationalised.
4. Corpus access and licensing conditions vary.
5. A corpus may fail to attest rare or historical senses that are present in a dictionary.
6. A dictionary may group related uses that clustering separates.

## Ethical, legal, and data management notes

Use only data that you are authorised to access and process. Respect each provider's terms, copyright, rate limits, and redistribution restrictions. Do not upload restricted full-text corpus data or dictionary dumps to GitHub. Store API credentials in environment variables; never commit secrets.

## Outputs

The pipeline creates:

- `results/lexicographic_mismatch_results.csv`
- `results/descriptive_statistics.csv`
- `results/correlation_results.txt`
- `results/language_comparison.txt`
- `results/mismatch_histogram.png`
- `results/dictionary_vs_corpus_scatter.png`
- `results/mismatch_by_language.png`
- `results/top_50_candidates.png`

Outputs are only empirical once real, documented data have been supplied.

## Citation

See `CITATION.cff`. Cite the specific dictionary and corpus versions used in any publication, alongside this repository and the embedding/clustering software.

## License

The code is released under the MIT License. This license does not apply to third-party dictionary or corpus content placed in the repository; such content remains subject to its own terms.
