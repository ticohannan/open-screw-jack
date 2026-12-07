# Handing a design over to SolidWorks: the runbook

Step by step, for someone who has not done it before. It moves one design from this repo
(`ticohannan/open-screw-jack`) to the SolidWorks workstation, has it built there, and brings the result back.

The copy, commit and check commands below were run on 2026-11-25 against a scratch clone of `sw-parts`
with kit commit `bab722e`, in bash on Linux. Parts and studies built this way since then are published under [`solidworks/`](../../solidworks/README.md).

## Summary

- **Three places do the work.** This project designs and writes the specs. The workstation session builds them in SolidWorks. The SolidWorks project chat reviews results and plans kit changes.
- **Hand over one design at a time, C1 first.** One design is one request, one build session, one report.
- **You paste prompts:** one to the design project to copy files, one or two into the Claude Code tab on the workstation, and one back to the design project.
- **Parts, assemblies and static or buckling studies can all be built and run.** The kit's request checker reads assembly and analysis requests (G13 is fixed).
- **SOLIDWORKS files are published only under `solidworks/` here**, with `tools/publish_solidworks.py` (see "Publishing SOLIDWORKS files and results here").

## Who does what

| Name used here | What it is | Where it runs | What it can touch |
|---|---|---|---|
| **This project** | the "House Rebuild Tools" Project on claude.ai, with `ticohannan/open-screw-jack` | Anthropic's cloud | this repo; it can read `sw-parts` and `sw-claude-kit`, and push to `sw-parts` only if you allow it |
| **SolidWorks project chat** | the claude.ai Project for `sw-claude-kit` | Anthropic's cloud | plans, request reviews, kit design; it cannot reach SolidWorks |
| **Workstation session** | Claude Code started in the kit folder on the SolidWorks computer | your Windows workstation | SolidWorks, the kit, `workspaces/sw-parts` |
| **You** | | | approving pushes, starting SolidWorks, reading reports |

Words used below:

- **kit**: `ticohannan/sw-claude-kit`, the tools that drive SolidWorks.
- **workspace**: a repo of requests, specs and results that the kit builds from. `ticohannan/sw-parts` is the one for parts.
- **request**: `requests/<name>.md`, what to build and how to tell it is right.
- **spec**: `specs/<name>.json`, the part or assembly in the kit's format, in millimetres.
- **draft**: `drafts/<name>/`, the offline preview of a spec (image and volumes) made here without SolidWorks.

## Before the first hand-over (once)

1. **SolidWorks workstation:** the kit is installed and its own tests pass (the kit's `setup/` scripts; not covered here).
2. **Claude desktop app** with the Claude Code tab, able to open the kit folder. Git for Windows installed (the kit uses its shell underneath; you don't type in it).
3. **The parts workspace inside the kit.** In the Claude Code tab, in the kit folder:

   > List the kit's workspaces. If sw-parts is missing, add https://github.com/ticohannan/sw-parts.

4. **Give the SolidWorks project chat read access to this repo:** in that chat, ask it to add `ticohannan/open-screw-jack`.

## The loop, one design

The example is C1. For another design change `c1` and `osj_c1_asm` (table at the end).

### Step 1. Refresh the hand-off here (this project)

Say to this project's chat:

> Regenerate the SolidWorks hand-off and tell me whether every kit check passes.

It runs, in this repo:

```
python analysis/14_solidworks_handoff.py
python handoff/solidworks/check_with_kit.py ../sw-claude-kit
python handoff/solidworks/make_requests.py
```

and commits. Skip this step if nothing changed since the last commit that touched `handoff/solidworks/`.

### Step 2. Copy the files into sw-parts

Ask the design project (claude.ai) to do it:

> Push the C1 files to sw-parts.

It runs `copy_to_sw_parts.sh` against its own clone of `sw-parts`, runs the kit's request check on each request, commits and pushes to `main`, and shows the file list: only `requests/`, `specs/`, `drafts/` (and for studies `sim/`) files named `osj_c1_*`.
Nothing is copied or typed on the workstation.

(For reference, the same by hand in a shell, in the kit folder: `bash <open-screw-jack>/handoff/solidworks/copy_to_sw_parts.sh workspaces/sw-parts parts c1`, then commit and push in `workspaces/sw-parts`. The script copies only; it never touches `results/` or `reports/`.)

### Step 3. Start a workstation session

1. Start SolidWorks. The kit never starts it for you.
2. In the Claude desktop app, open the Claude Code tab and start a session in the kit folder.
3. Use a fresh session for each design: the kit counts token cost per request, and a fresh session also starts the kit's SolidWorks server from the current code.

Everything on the workstation is done by pasting prompts into that tab: syncing, building, running studies, merging kit branches, restarting the server, pushing. No shell is needed.

### Step 4. Prompts for the workstation session

Paste these one at a time.

**4a. Sync and check**

> Sync sw-parts, then run request_check on sw-parts:osj_c1_asm and show me every line it prints.

Expected: the sync reports nothing waiting, or pulls the commit from step 2, and the check ends "ready for a build session".
Any FAIL is real. Stop and bring it back to this project (step 7).

**4b. Build**

> Implement sw-parts:osj_c1_asm. If any check fails, set Status: needs-info and build nothing. Build the three parts from their specs as written, then the assembly, publish each, and write the reports.

Expected, from the kit's own rules:

- three native parts (`osj_c1_body`, `osj_c1_nut`, `osj_c1_screw`), each with step volumes equal to `drafts/<part>/metrics.json`;
- the assembly with no interference in `Extended` and `Retracted`;
- `results/<part>/report.md` for each, a commit in `sw-parts`, and a one-line cost summary;
- a list of what was left open in SolidWorks, if anything.

**4c. If it stops with a question,** answer it there if it is about the workstation (a material name, a dialog). If it is about the design (a dimension, a clearance), stop and take it to step 7.

### Step 5. Read the result

The reports are in `sw-parts/reports/osj_c1_*.md` on GitHub, and the SolidWorks project chat syncs that folder.
Check three numbers against the request:

| Check | Where | Pass |
|---|---|---|
| step volumes | report, build checks | equal to the request, to 0.1 % |
| interference | assembly report | none |
| assembly mass | assembly report | within 3 % of the weight in the request |

### Step 6. Bring it back (this project)

Say to this project's chat:

> sw-parts has results for osj_c1_asm. Pull the reports, record them under handoff/solidworks/results/ with the sw-parts commit, and fill in TEST_MATRIX.md.

### Step 7. When something has to change

The design lives here; the build copy lives in `sw-parts`. Change one place at a time.

- **Before a build:** change it here (`osj/designs.py`), rerun step 1, copy again. The script overwrites a request only while its status is `open`.
- **After a build:** the `sw-parts` copy is the one that counts. Tell this project's chat what the report says. It writes a new revision of the request in `sw-parts` (a **Revisions** entry, status back to `open`) and makes the same change here.

## What to ask the SolidWorks project chat

That chat does not build anything. Use it for the kit itself. Useful prompts:

> Read handoff/solidworks/README.md, KIT_GAPS.md and TEST_MATRIX.md in ticohannan/open-screw-jack. Which of gaps G1 to G14 are already in the kit's plans, and in what order would you build the rest?

> request_check fails every assembly request with "unknown key 'kind'" and every "Kind: analysis" request on missing sections (open-screw-jack KIT_GAPS.md G13). Plan the fix and its tests.

> Review sw-parts/reports/osj_c1_asm.md against its request. Anything the next four designs should change before I hand them over?

Kit code changes are then made by a workstation session in a kit worktree, as the kit's own instructions say. That is separate from building a part.

## The analysis studies

The studies (`sim/<study>/study.json` with their `Kind: analysis` requests) repeat this repo's finite-element cases as a second, independent analysis.
The kit's request checker accepts them and its simulation runner (`sim_run`, or `kit -m swbridge.simrun <study.json>` for long mesh ladders) runs static and buckling studies, applies `keep_out_mm`, and writes `results.json` and plot PNGs next to the study.
Copy them like the parts (`copy_to_sw_parts.sh <sw-parts> studies <design>`), then on the workstation:

> Sync sw-parts, then run sw-parts:<study> with sim_run, with plots, and report against its acceptance table. Push.

Stress at a sharp inside corner keeps rising as the mesh gets finer, so stress references here are the largest value with nodes within 3 mm of the face's edges left out (`keep_out_mm: 3`), never a plain maximum or percentile.

### Keeping the workstation's sandbox small

A clean `sim_run` deletes the part's earlier Simulation result files (`.CWR`); `--keep-results` keeps them.
When `sw_status` reports `sandbox_results` (over the result budget), ask the workstation session: "Run sandbox_gc as a dry run, show me what it would delete, then apply it."
Bulk result files never go in git (`kit scripts/artifacts.py push` for any that must be kept).

## Publishing SOLIDWORKS files and results here

The SOLIDWORKS seat is an education licence, so its files carry non-commercial terms. In this repo they go only under `solidworks/` (CC BY-NC 4.0, see `LICENSING.md`); everything else stays BSD-3-Clause. sw-parts itself stays private.

After designs or studies are built and pushed in sw-parts, ask the design project:

> sw-parts has new results for <designs or studies>. Publish them under solidworks/.

It runs, in its clone of this repo:

```
git -C <sw-parts> pull
python tools/publish_solidworks.py <sw-parts>
python tools/origin_check.py --strict
git add solidworks && git commit -m "solidworks: <designs or studies>" && git push
```

`publish_solidworks.py` copies, per design, the native parts and assembly, the STEP files SOLIDWORKS exported and its screenshots into `solidworks/parts/<KEY>/`; per study, the plots and `results.json` (file paths cut to the file name, run times and pass/fail fields left out) into `solidworks/studies/<study>/`; and it rewrites `solidworks/comparison/README.md`, which gives each result for the jack from both analyses with their inputs.
It does not copy the workspace's reports or build logs: they grade the program against tolerances and hold local paths.
Never put a SOLIDWORKS number, plot or file in `docs/`, `results/` or `cad/`; point to `solidworks/comparison/` instead.

## Designs and their names

| Design | Filter for the copy script | Request to implement | Parts |
|---|---|---|---|
| C1 cost build | `c1` | `osj_c1_asm` | body, nut, screw |
| S1 strength build | `s1` | `osj_s1_asm` | body, nut, screw |
| M1-F guided Acme | `m1f` | `osj_m1f_asm` | body, nut, screw |
| X1 low-clearance cost | `x1` | `osj_x1_asm` | base, screw, head |
| X2 low-clearance strength | `x2` | `osj_x2_asm` | base, screw, head |
| J1 joist jack | `j1` | `osj_j1_asm` | body, nut, screw |
| J1-C joist jack, C1 stock | `j1c` | `osj_j1c_asm` | body, nut, screw |
| TC tall cost build | `tc` | `osj_tc_asm` | foot, nut, socket, post, cap |
| TS tall strength build | `ts` | `osj_ts_asm` | outer, inner, nut, screw |

Suggested order: C1, X1, J1, S1, X2, TC, TS, M1-F, J1-C. C1 proves the loop; X1 and J1 each add one new shape (a nut through a plate; a channel head).

## What can go wrong

| Symptom | Cause | What to do |
|---|---|---|
| `ERROR: ... is not a kit workspace` | wrong folder given to the script | give it the folder that holds `swkit.json` |
| `SKIPPED requests/osj_..._asm.md (Status: built ...)` | that design was already built | revise the request in `sw-parts` (step 7); do not force the copy |
| `git push` rejected | `sw-parts` moved on | `git pull --rebase` in `workspaces/sw-parts`, then push. Never force-push |
| request_check prints a FAIL other than the `kind` line | the request is not ready | stop; bring the lines to this project |
| `WARN REQ_FASTENER_NOT_ON_HAND ... M1` on `osj_m1f_asm` | the checker reads the design name M1-F as an M1 screw | ignore; it is a warning |
| a tool answers `"busy": true` | another session holds SolidWorks | wait and retry; the kit queues sessions |
| a tool answers `"solidworks": "not running"` | SolidWorks is closed | start it yourself |
| step volume differs from the draft | kit or SolidWorks built a feature differently | the session reports `first_divergence`; bring it back here |

## What this runbook does not cover

- Installing the kit or SolidWorks.
- Drawings from SolidWorks: the kit draws turned parts only (G8). Shop drawings come from `docs/portfolio/` here.
- Any test of a built jack.
