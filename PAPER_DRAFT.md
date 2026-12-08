# Automatic Detection of Form–Meaning Mismatches in French and German Dictionaries

**Author:** Anas Driyer  
**Status:** Research protocol / computational pipeline; empirical results pending.

## Abstract

This project proposes a corpus-based computational framework for investigating the relationship between dictionary sense inventories and meanings attested in corpus usage in French and German. The Trésor de la langue française informatisé (TLFi) and the Digitales Wörterbuch der deutschen Sprache (DWDS) serve as authoritative lexicographic baselines. Polysemous entries are identified through dictionary sense inventories, while contextual occurrences are represented using transformer-based embeddings and grouped through unsupervised clustering. The resulting semantic clusters are treated as candidate usage patterns and must be validated against dictionary definitions before being interpreted as additional senses. The study operationalises potential underrepresentation as the difference between validated corpus-based sense counts and dictionary sense counts. It further proposes language-specific descriptive statistics, correlation analyses, non-parametric comparisons, and visualisations. The project is designed as a reproducible research pipeline. No empirical claims are made until authorised dictionary and corpus data have been collected and manually evaluated.

**Keywords:** computational lexicography; corpus linguistics; polysemy; contextual embeddings; semantic clustering; French; German; dictionary coverage.

## 1. Introduction

Dictionaries provide structured accounts of lexical meaning, but lexical usage is dynamic and context-sensitive. Corpus evidence can reveal recurrent contextual patterns that are not immediately apparent from a dictionary's existing sense structure. Computational methods offer a way to identify such patterns at scale and direct lexicographers towards entries that merit closer inspection.

The present study investigates potential discrepancies between the sense inventories of two established dictionary resources: TLFi for French and DWDS for German. It does not seek to rank dictionaries by quality. Instead, it treats each dictionary as the authoritative baseline for its language and asks whether corpus-attested usage provides evidence of additional semantic distinctions.

## 2. Research questions

1. To what extent do TLFi and DWDS sense inventories correspond to semantic patterns identified in corpus usage?
2. Which lexical items show the strongest evidence of potential underrepresentation?
3. Do potential discrepancies vary by language, part of speech, frequency, genre, or semantic domain?
4. To what extent can contextual embeddings and unsupervised clustering support the discovery of candidate meanings?
5. How can such a workflow support lexicographic revision and bilingual dictionary compilation?

## 3. Hypotheses

- H1: A subset of polysemous lexical entries exhibits recurrent corpus patterns not clearly represented by the dictionary's existing sense descriptions.
- H2: Candidate underrepresentation varies across parts of speech and semantic domains.
- H3: The distribution of mismatch scores differs between the French and German datasets.
- H4: Contextual embeddings can help identify candidate semantic distinctions, provided that clustering output is manually validated.

## 4. Data and resources

The French dictionary baseline is TLFi, accessed through CNRTL. The German baseline is DWDS. Proposed corpus resources include Frantext and Sketch Engine for French, and DWDS Corpus, DeReKo, and Sketch Engine for German. Data collection must comply with provider access conditions, copyright, and redistribution restrictions.

For every dictionary entry, the dataset records lemma, language, part of speech, sense count, sense descriptions, source, entry URL, and extraction date. Only entries with at least two dictionary senses enter the primary polysemy dataset.

Corpus occurrences are recorded with lemma, language, part of speech, contextual sentence, corpus, document identifier, date, and genre where available. Sampling should be balanced across genres and periods where feasible.

## 5. Method

### 5.1 Lexical inventory

Dictionary entries are extracted and filtered using a threshold of two or more senses. The original sense hierarchy is preserved. The counting protocol must state how numbered senses, sub-senses, idioms, homonyms, and usage labels are treated.

### 5.2 Corpus sampling

Occurrences are retrieved for each lemma. A target of 300–500 contexts per lemma is desirable, with a minimum threshold established before analysis. Low-frequency entries are retained in a separate low-evidence category rather than being assigned unreliable cluster counts.

### 5.3 Contextual representation

Sentence-level contextual representations are generated using multilingual and language-specific transformer models. Candidate models include XLM-RoBERTa, CamemBERT, FlauBERT, and German BERT. Model selection is evaluated on a manually annotated development sample.

### 5.4 Clustering

The pipeline uses dimensionality reduction and HDBSCAN to group contextual representations. Clustering parameters are tuned on development data and sensitivity analyses are reported. Noise points are not counted as senses.

### 5.5 Semantic validation

A cluster is not automatically equivalent to a lexical sense. Representative contexts are inspected and compared with dictionary definitions. Annotators distinguish semantic senses from topical variation, named entities, syntactic alternations, idioms, domain-specific contexts, and corpus artefacts. A candidate additional sense is recorded only when recurrent contextual evidence supports a coherent interpretation not clearly covered by the dictionary.

### 5.6 Mismatch operationalisation

For lexical item *w*:

**M(w) = validated corpus sense count − dictionary sense count**

Positive values indicate candidate underrepresentation; zero indicates numerical agreement; negative values indicate more dictionary senses than corpus clusters were identified. Numerical agreement is not semantic equivalence, so a separate cluster-to-sense alignment assessment is required.

## 6. Statistical analysis

The analysis reports the number of entries, mean and median dictionary senses, mean and median validated corpus senses, mismatch distribution, standard deviation, and percentage of entries with positive mismatch. Pearson and Spearman correlations assess associations between dictionary and corpus sense counts. Welch's independent-samples t-test and Mann–Whitney U test compare French and German mismatch distributions. Effect sizes and confidence intervals should accompany significance tests. Multiple testing should be controlled where relevant.

Language comparisons are interpreted cautiously because the dictionaries may differ in sense granularity and the corpora may differ in size, genre, and historical coverage.

## 7. Reliability and validity

The study should use a manually annotated sample from both languages. At least two annotators should independently review candidate clusters where feasible. Inter-annotator agreement should be reported using an appropriate statistic, such as Cohen's kappa for two annotators and categorical labels. Clustering stability should be evaluated under alternative parameters and, where possible, alternative embedding models.

## 8. Expected contribution

The project aims to provide a reproducible workflow for locating lexical entries that merit lexicographic review. It combines dictionary structure, corpus evidence, contextual representation, clustering, and human semantic validation. Its contribution is methodological: computational methods prioritise candidates for expert examination rather than replacing lexicographic judgement.

## 9. Limitations

Corpus frequency does not directly measure lexical meaning. Clusters may reflect genre, topic, register, syntax, or named entities rather than distinct senses. Rare dictionary senses may not occur in the selected corpus sample. Sense granularity differs across dictionaries. Consequently, raw mismatch scores are diagnostic signals and must not be interpreted as definitive measures of dictionary quality.

## 10. Conclusion

This research protocol outlines a computational approach to comparing authoritative dictionary sense inventories with corpus-attested semantic patterns in French and German. By combining contextual embeddings with clustering and manual validation, it aims to identify potential gaps in lexicographic coverage while preserving the central role of dictionary evidence and expert interpretation.

## References and resources

- CNRTL. Trésor de la langue française informatisé. https://www.cnrtl.fr/
- DWDS. Digitales Wörterbuch der deutschen Sprache. https://www.dwds.de/
- Frantext. https://www.frantext.fr/
- Sketch Engine documentation. https://www.sketchengine.eu/documentation/
- Reimers, N. & Gurevych, I. (2019). Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks. *Proceedings of EMNLP-IJCNLP*.
- Devlin, J., Chang, M.-W., Lee, K. & Toutanova, K. (2019). BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding. *Proceedings of NAACL-HLT*.
- Conneau, A. et al. (2020). Unsupervised Cross-lingual Representation Learning at Scale. *Proceedings of ACL*.
- McInnes, L., Healy, J. & Astels, S. (2017). hdbscan: Hierarchical density based clustering. *Journal of Open Source Software*, 2(11), 205.
- McInnes, L., Healy, J. & Melville, J. (2018). UMAP: Uniform Manifold Approximation and Projection for Dimension Reduction. arXiv:1802.03426.

*Bibliographic details and model versions should be checked and completed before journal submission.*
