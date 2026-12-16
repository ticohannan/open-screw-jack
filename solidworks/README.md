# SOLIDWORKS copies and re-runs

Files in this folder were created with SOLIDWORKS Student Edition for educational purposes.
They carry that seat's education marks and are provided for non-commercial, educational use
only (CC BY-NC 4.0, see [`LICENSE`](LICENSE) in this folder). For any other use, take the
equivalent files outside this folder: they were produced without SOLIDWORKS and are
BSD-3-Clause. SOLIDWORKS is a trademark of Dassault Systèmes SolidWorks Corp.; this project
is not affiliated with or endorsed by it.

## What goes here

Everything SOLIDWORKS saved, exported, rendered or computed, and nothing else:

| Path | Contents |
|---|---|
| `parts/<design>/` | native parts and assemblies (`.SLDPRT`, `.SLDASM`), drawings (`.SLDDRW`, PDF), STEP files exported by SOLIDWORKS, screenshots |
| `studies/<case>/` | SOLIDWORKS Simulation results and plots for a case of this repo (static, buckling), with the study definition and a short report |
| `comparison/` | tables and figures that put SOLIDWORKS' numbers beside the results in `results/` |

The designs themselves are in [`cad/`](../cad/) (STEP written by Open CASCADE from
`osj/cad.py`) and the analyses in [`results/`](../results/); those are BSD-3-Clause and are the
files to build from. The specs the SOLIDWORKS models were built from are in
[`handoff/solidworks/`](../handoff/solidworks/README.md) (written here, BSD-3-Clause).

## How results are stated

A SOLIDWORKS study here repeats a case that was first run with the open tools, as a second,
independent analysis of the same jack. Results are given for the jack, each with its inputs:
for example "elastic buckling load of C1, every joint bonded: 36.8 kip (CalculiX), 36.6 kip
(SOLIDWORKS Simulation)". This folder holds no run times, no ranking of programs and no
statement about the accuracy of SOLIDWORKS.

## Contents

`parts/` (C1, C1A, S1, X1, X2, J1, J1C, TC, TS), `studies/` (one folder per study; each is listed in the comparison) and `comparison/README.md`. They are copied from the
SOLIDWORKS workspace with `python tools/publish_solidworks.py <workspace>` (that script is BSD-3-Clause).
