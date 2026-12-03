# ArchiMate 4 relationship tables (Appendix B.5)

Transcription of the six relationship tables in Appendix B.5 of the ArchiMate 4
Specification (C260). The source tables are published only as PNG images.

- `*.tsv`: one file per table. Columns are the source ("From") elements, rows
  the 42 target ("To") elements. `BA` is Business and Application, `IM` is
  Implementation and Migration.
- `archimate4-relationships.json`: `{source: {target: letters}}`, built by
  `build.py`. Letters: (a)ccess, (f)low, a(g)gregation/composition,
  ass(i)gnment, i(n)fluence, ass(o)ciation, (r)ealization, (s)pecialization,
  (t)riggering, ser(v)ing. Upper case is a direct relationship, lower case a
  derived one.
- `diff.txt`: cells that differ from Archi's ArchiMate 3.2 `relationships.xml`,
  with each generic v4 Common element compared with its v3 Business variant.
  Regenerate with `python build.py <path to Archi relationships.xml>`.
- `build.py` also writes
  `drawio/src/main/webapp/js/diagramly/ArchiMate4RelationshipData.js`, which
  the fork uses to check relationships.

Junctions, Grouping/Plateau composition and relationships to relationships are
in Table B-1, not in these tables.

## Verification

All cells were read from the images once. The 166 cells that differ from
Archi 3.2, and every cell in four columns that were partly cropped in the first
reading, were read again at higher resolution. That second reading corrected
one cell (Grouping to Device). Cells equal to Archi 3.2 are cross-checked by
that agreement.

## Anomalies in the specification

These cells were read correctly but have no support in the specification text:

- Specialization (`S`) from Business Object, Data Object, Artifact and Material
  to Deliverable.
- Specialization (`S`) from Artifact to Data Object and from Material to
  Business Object.

Specialization between Artifact and Material is supported by the text: technology passive structure
elements may specialize each other (chapter 10).
