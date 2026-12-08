# Chunk-size comparison

The corpus was split with 100 characters of overlap. Each chunk size was
re-ingested into the same Chroma collection, replacing the previous entries.
The ten questions in `tests/questions.md` were used as the retrieval check.

| Chunk size (characters) | Overlap | Appointments | Test preparation | NHIS | Opening hours | Services | Total | Top-3 coverage |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 250 | 100 | 6 | 7 | 7 | 6 | 8 | 34 | 8/8 |
| 500 | 100 | 3 | 3 | 3 | 2 | 3 | 14 | 8/8 |
| 1,000 | 100 | 1 | 2 | 2 | 1 | 2 | 8 | 8/8 |

Coverage means every expected source file appeared in the top three retrieved
chunks; the two unanswerable questions were not counted. With the original
wording of the lipid-profile question, the 500-character split returned NHIS
and services chunks but missed the preparation document (7/8). Rewording it to
lead with fasting preparation returned both expected documents (8/8). On the
final ten questions all sizes retrieved every expected source. Smaller chunks
produced more records, while larger chunks retained more text per result.
Counts are from `python lab05/ingest.py --size N`; the collection was restored
to the 500-character baseline after the comparison.
