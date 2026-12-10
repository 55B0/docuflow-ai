# Evaluation plan

No extraction or retrieval benchmarks have been run. The foundation tests cover software behaviour only.

Build fictional English and German datasheets with varied layouts, missing fields, conflicting values and equivalent units. Label the expected field, normalized value, unit, page and source span by hand. Keep entire layout families out of the tuning set for the final comparison.

| Question | Measurement |
| --- | --- |
| Did we extract the correct fields? | Count exact normalized matches as true positives. A wrong value adds a false positive and a missed reference. Report precision, recall and their harmonic mean. |
| Did we classify correctly? | Correct document labels divided by labelled documents. |
| Did retrieval find evidence? | Average fraction of relevant pages found in the first K results for answerable questions. |
| Were citations useful? | Fraction of citations that support their associated claim on manual review. |
| Did the model invent facts? | Fraction of factual answers with at least one unsupported claim. Track abstentions separately. |
| How much work remains? | Fraction of reviewed fields corrected by a person and median processing time per document. |

Compare rules, model and hybrid approaches using the same fixtures. Record sample counts, model versions, hardware and configuration. Mark undefined ratios as unavailable.
