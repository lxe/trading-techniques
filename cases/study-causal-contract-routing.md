# Launch gating and a warmup ambiguity in funding estimates

**mixed**

The router uses modeled launch dates of May 3 and December 6, 2021 for two micro contracts. Synthetic tests force zero and 1,000 basis points after launch and expect different classifications. A portfolio with neither underlying has zero modeled carry. The loader shifts the rolling estimate but then backfills initial gaps, potentially importing later information. The cost routine also rechecks the threshold daily while classification is attached at entry. The override tests do not settle either issue.
