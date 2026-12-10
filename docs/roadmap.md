# Learning roadmap

The MVP ends at Phase 4. A user should be able to take one synthetic datasheet from upload to approved JSON locally, without a model or cloud service.

| Phase | Goal | Exit check |
| --- | --- | --- |
| 0 · Planned | Architecture and scope | Trace a request and identify the first data model. |
| 1 · Implemented | Backend foundation | Apply a fresh migration, start the API, verify 200 and 503 responses and run the checks below. |
| 2 · Next | PDF ingestion | Parse a multi-page fixture with tables, preserve page numbers, reject duplicates and flag scans. |
| 3 | Rule-based extraction | Normalize units, preserve evidence and score fields against labelled samples. |
| 4 | Review and export | Correct a field in Streamlit, approve the document and export JSON. Block unapproved exports. |
| 5 | Retrieval | Find a known passage using local embeddings and compare keyword retrieval. |
| 6 | Generative AI | Answer with page citations, abstain on missing evidence and measure extraction errors. |
| 7 | Automation | Retry a mock ERP export without duplicating a record. |
| 8 | Evaluation | Compare approaches on a held-out dataset and document failures. |
| 9 | Distribution | Reproduce setup from a clean checkout, run CI and package with Docker. |

## Phase 1 checkpoint

- Install the locked environment and apply revision 0001 twice safely.
- Confirm that a duplicate digest fails even if the filename changes.
- Verify that the API reports 503 before migration and 200 afterwards.
- Run the [README checks](../README.md#check-your-changes) and query the running service.
- Explain why the API and Alembic must use the same path before moving to PDF processing.
