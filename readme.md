## Plan: Trademark Legal Confusion Detection Using NICE Classification

**TL;DR:** Research to detect legal trademark confusion by analyzing trademark name similarity and NICE classification data. The approach involves data exploration to understand legal confusion rules (same name issues), analyzing NICE classifications for additional context, and building a semantic similarity model between trademark names and class descriptions.

### Steps

1. **Explore and clean trademark data** in [building_notebook.ipynb](notebooks/building_notebook.ipynb) — analyze `2025_08_21_Results_CFSimilarity.xls` to understand data structure, label distribution (Identical, Similar, etc.), and edge cases (e.g., abbreviations like TSMC).

2. **Analyze NICE classification structure** using [NICE_classification_table.xlsx](dataset/NICE_classification_table.xlsx) — extract class codes, descriptions, and understand how classes relate to trademark legal conflict rules.

3. **Identify legal confusion patterns** — document rules for when same/similar names violate trademark law (same class = conflict, different class = allowed), and handle edge cases where names don't represent their purpose (abbreviations, acronyms) => ????.

4. **Build semantic similarity model**
   
   **4.1 Baseline Approach:**
   - Use pre-trained sentence transformers (e.g., `all-MiniLM-L6-v2`, `paraphrase-multilingual-MiniLM-L12-v2`, `Google Gemma`, `API OpenAI embedding`)
   - Compute cosine similarity between trademark name embeddings and NICE class description embeddings
   - Set similarity threshold to classify conflict levels
   
   **4.2 Enhanced Approaches (if baseline insufficient):**
   - Fine-tune SBERT on trademark domain data using contrastive learning
   - Combine name similarity + class similarity as multi-feature input
   - Add character-level features (Levenshtein distance, Jaro-Winkler) for abbreviation handling
   - Use cross-encoder models for more accurate pairwise similarity
   
   **4.3 Handling Edge Cases:**
   - Note: These cases do not exist in current dataset, but if in real-world problem, maybe it needs to be concerned
   - Abbreviation expansion (TSMC → Taiwan Semiconductor Manufacturing Company)
   - Multi-language trademark names
   - Special characters and phonetic similarity

5. **Evaluate and validate model**
   
   **5.1 Metrics:**
   - **Accuracy**: Overall correctness across all labels
   - **Precision/Recall/F1-score**: Per-class and macro/micro averaged
   - **Confusion Matrix**: Visualize misclassification patterns
   - **AUC-ROC**: For binary conflict/no-conflict threshold tuning
   
   **5.2 Evaluation Strategy:**
   - Train/validation/test split (e.g., 70/15/15)
   - K-fold cross-validation for robust estimates
   - Stratified sampling to handle class imbalance
   
   **5.3 Revision Loop (if results not satisfactory):**
   ```
   Poor Performance → Diagnose → Revise
   ─────────────────────────────────────
   Low Precision    → Too many false positives → Raise similarity threshold
   Low Recall       → Missing true conflicts   → Lower threshold or add features
   Class Imbalance  → Skewed predictions       → Revise Step 1 (resample/augment data)
   Abbreviation errors → Model can't understand → Revise Step 3 (add expansion rules)
   Cross-class errors  → NICE class not helping → Revise Step 2 (better class features)
   Overall low scores  → Weak embeddings        → Revise Step 4.2 (fine-tune or change model)
   ```

6. **Iterate and finalize** — based on evaluation, loop back to relevant steps until target performance is achieved (e.g., F1 ≥ 0.85)

### Further Considerations

1. **What similarity labels exist in your data?** I see "Identical" mentioned — are there others like "Similar", "Confusing", "Different"? This affects model output design.

2. **Do you have access to additional trademark metadata?** (e.g., registration dates, owner info, visual/logo similarity) — could enhance conflict detection beyond name+class.

3. **What's the target output?** Binary classification (conflict/no conflict) or multi-class similarity scoring?

---

## Team Timeline & Task Delegation

**Period:** 1 week per phase  
**Start Date:** Week 1

### Timeline Overview

| Week | Phase | Member A | Member B | Member C |
|------|-------|----------|----------|----------|
| 1 | Data Exploration | Explore trademark data structure | Analyze NICE classification | Document data statistics & issues |
| 2 | Feature Engineering | Extract name features | Extract class features | Merge features & create dataset |
| 3 | Baseline Model | Implement SBERT embeddings | Implement cosine similarity | Build prediction pipeline |
| 4 | Evaluation v1 | Compute metrics (Acc, F1) | Build confusion matrix & viz | Analyze error patterns |
| 5 | Model Enhancement | Fine-tune / try other models | Add character-level features | Combine multi-feature approach |
| 6 | Final Evaluation | Final metrics & comparison | Documentation & results | Prepare presentation/report |

### Detailed Task Breakdown

#### Week 1: Data Exploration (Step 1-2)
| Member | Tasks | Deliverables |
|--------|-------|--------------|
| **A** | Explore `2025_08_21_Results_CFSimilarity.xls`, understand columns, label distribution | Data summary notebook |
| **B** | Parse `NICE_classification_table.xlsx`, extract class codes & descriptions | NICE class dictionary/mapping |
| **C** | Count records per label, identify edge cases (abbreviations, duplicates) | Data quality report |

#### Week 2: Feature Engineering (Step 3)
| Member | Tasks | Deliverables |
|--------|-------|--------------|
| **A** | Extract trademark name features (tokenization, normalization) | Name preprocessing pipeline |
| **B** | Extract NICE class description embeddings | Class embedding matrix |
| **C** | Merge name + class features, create train/val/test splits | Final dataset ready for modeling |

#### Week 3: Baseline Model (Step 4.1)
| Member | Tasks | Deliverables |
|--------|-------|--------------|
| **A** | Implement sentence transformer (e.g., `all-MiniLM-L6-v2`) for name embeddings | Embedding generation code |
| **B** | Implement cosine similarity computation between name & class embeddings | Similarity scoring function |
| **C** | Build end-to-end prediction pipeline with threshold tuning | Baseline model notebook |

#### Week 4: Evaluation v1 (Step 5.1-5.2)
| Member | Tasks | Deliverables |
|--------|-------|--------------|
| **A** | Compute Accuracy, Precision, Recall, F1-score (per-class & macro) | Metrics report |
| **B** | Generate confusion matrix, ROC curves, visualizations | Evaluation visualizations |
| **C** | Analyze misclassified samples, identify error patterns | Error analysis document |

#### Week 5: Model Enhancement (Step 4.2 + 5.3)
| Member | Tasks | Deliverables |
|--------|-------|--------------|
| **A** | Try alternative models (fine-tuned SBERT, cross-encoder, OpenAI API) | Model comparison results |
| **B** | Add character-level features (Levenshtein, Jaro-Winkler) | Enhanced feature set |
| **C** | Combine multiple features, retrain and compare | Multi-feature model |

#### Week 6: Final Evaluation & Wrap-up (Step 6)
| Member | Tasks | Deliverables |
|--------|-------|--------------|
| **A** | Final metrics comparison across all models | Final performance table |
| **B** | Write documentation, methodology, results summary | Project documentation |
| **C** | Prepare presentation slides / final report | Presentation materials |

### Collaboration Points
- **End of each week:** Team sync meeting to review progress and blockers
- **Week 4 → Week 5 transition:** Critical decision point — if baseline F1 ≥ 0.85, skip to Week 6; otherwise proceed with enhancement
- **Shared resources:** All members contribute to shared notebook in `notebooks/`
