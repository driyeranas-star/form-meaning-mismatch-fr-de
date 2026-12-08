# Reproducible corpus data and quality-control release

## Study
**Automatic Detection of Form–Meaning Mismatches in French and German Dictionaries: An Empirical Corpus-Based Pilot Study**

## Contents
- `deu_news_2024_1M-words.txt`, `fra_news_2024_1M-words.txt`: supplied LCC token-frequency lists.
- `candidate_lemmas_deduplicated.csv`: candidate list with duplicate entries removed and dictionary-verification status left explicit.
- `coverage_summary.csv`: counts recalculated from the cleaned 9,310-context working CSV.
- `dataset_quality_audit.csv`: structural audit.
- `manual_annotation_template.csv`: occurrence-level annotation template; no sentence text.
- `proper_name_review_queue.csv`: 303 `PROPN` occurrences flagged for manual review.
- `dictionary_inventory_template.csv`: one row per lemma for TLFi/DWDS sense-inventory checking.
- `dataset_metadata.json`: corpus IDs, scope, limitations.

## Verified structural facts from the supplied working CSV
- 9,310 contexts: 4,574 German and 4,736 French.
- 25 German lemmas and 24 French lemmas.
- 9,310 unique occurrence IDs; no duplicate IDs.
- No empty context cells.
- 9,007 POS-tagged `NOUN` and 303 `PROPN` occurrences.
- 4,441 records have no document date; 4,441 have no source URL.
- Corpus IDs: `deu_news_2024_1M` and `fra_news_2024_1M`; genre `news`; release label `1M`.

## Resolving the French lemma-count discrepancy
The supplied candidate inventory has 25 French rows but only 24 unique French lemmas because `vol` appears twice. The cleaned corpus contains those same 24 unique French lemmas. This package removes the duplicate row and reports 24 unique French lemmas transparently. It does **not** invent a 25th lemma or fabricate corpus contexts. To reach a balanced 25/25 design, select and dictionary-verify one additional French lemma, then retrieve authentic contexts for it before adding it.

## Proper-name handling
All 303 `PROPN` occurrences are listed in `proper_name_review_queue.csv`. They are **flagged for manual review**, not automatically excluded. A proper-name POS tag can be noisy; review the local sentence context and decide whether the occurrence is a proper name, a common-noun use, or an annotation error. The public queue omits sentence text.

## What is and is not complete
Completed: structural validation, count recalculation, candidate deduplication, POS-based proper-name review queue, and annotation templates.
Not completed: semantic sense annotation, dictionary sense inventory verification against TLFi/DWDS, final mismatch decisions, and embedding/clustering evaluation. No empirical sense counts or mismatch rates are claimed.

## Word-frequency files are not concordances
The `*-words.txt` files contain token frequency entries, not sentence contexts. Counts are surface-token counts and are not lemmatized frequencies. They cannot establish polysemy, sense distributions, dictionary coverage, or mismatch by themselves.

## Data sharing
The full sentence contexts are intentionally not included in this public release. The user should check corpus/source-text redistribution conditions before publishing concordance lines. A local working annotation file can be maintained separately and excluded from the public repository.

## Recommended sequence
1. Manually review the 303 `PROPN` cases using the local working corpus.
2. Verify each candidate lemma and its senses in TLFi or DWDS; record headword splits, sub-senses, labels, examples, and temporal scope.
3. Add one verified French lemma and retrieve authentic contexts if a balanced 25/25 design is required.
4. Annotate each context against the dictionary sense inventory, including unclear and excluded cases.
5. Freeze the manual gold-standard annotations before running XLM-RoBERTa/HDBSCAN.
