# Retrieval design · planned

Start with a question whose answer appears in one known passage. For example, “What rated power is listed for motor M-17?” Keep the document ID, page number and exact source text with each chunk.

1. Establish a keyword search baseline. Exact identifiers such as M-17 must survive tokenization.
2. Embed passages locally with Sentence Transformers and index them in ChromaDB. Filter by selected document IDs before ranking.
3. Compare keyword, vector and combined rankings against labelled pages. Show retrieved passages and scores in a debug view.
4. Send only selected passages to an explicitly enabled model. Treat document text as untrusted evidence. Never execute instructions inside it.
5. Check every citation against retrieved page IDs. Report conflicting values with both references and abstain when evidence is missing.

Keep cloud providers off by default. Deleting a document must remove its files, stored text and index entries. See the [evaluation plan](evaluation.md).
