# Licensing

The folder a file is in decides its license.

| Where | License | What |
|---|---|---|
| everything outside `solidworks/` | BSD-3-Clause, copyright Tico Hannan ([`LICENSE`](LICENSE)) | code, CAD written by Open CASCADE, solver inputs and results, tables, figures, documents, and the specs in `handoff/solidworks/` |
| `solidworks/` | CC BY-NC 4.0, copyright Tico Hannan ([`solidworks/LICENSE`](solidworks/LICENSE)) | files SOLIDWORKS saved, exported, rendered or computed, and tables that hold its numbers |
| `data/geotech/txdot/` | not licensed by this repo | copies of public reports posted by the Texas Department of Transportation; rights stay with their authors (TxDOT, Aviles Engineering, McClelland Engineers). Source links in [`data/geotech/README.md`](data/geotech/README.md). The values transcribed from them into `data/geotech/*.csv` are facts from those reports; the tables and code around them are BSD-3-Clause. |

The SOLIDWORKS files were made on an education seat, which is licensed for non-commercial use;
that is why they are under a non-commercial license and why they keep that seat's marks.
Every design in this repo also exists outside `solidworks/`, made without SOLIDWORKS, under
BSD-3-Clause.

## Rules for adding files

1. Anything SOLIDWORKS saved, exported, rendered or computed goes under `solidworks/` and
   nowhere else: native files, its STEP / STL / 3MF exports, drawing PDFs, screenshots,
   Simulation results and plots, and any table or figure that holds its numbers.
2. A file derived from one of those is the same (a mesh from a SOLIDWORKS part, a cropped
   screenshot). A file from `cad/` that was opened and saved again in SOLIDWORKS is too.
3. Education marks on those files stay as they are.
4. Documents outside `solidworks/` may link to it; they do not copy its numbers or pictures.
5. Comparisons are written as results for the jack, as described in
   [`solidworks/README.md`](solidworks/README.md).
6. Before committing: `python tools/origin_check.py --strict` (0 errors, 0 warnings). As a
   hook: `printf '#!/bin/sh\npython tools/origin_check.py --staged\n' > .git/hooks/pre-commit`.
