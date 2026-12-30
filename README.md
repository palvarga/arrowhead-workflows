# Arrowhead Workflow

Interactive visualizations and runnable kits for the two worked examples of the paper
*Arrowhead Workflow Choreography: a Formal Definition of Recipes and their Execution Model* (P. Varga, submitted to *Sensors*).

Both examples run on the Workflow Choreographer of
[eclipse-arrowhead/core-java-spring](https://github.com/eclipse-arrowhead/core-java-spring) release **4.6.2**,
using its executor model: every Step goes through a registered Choreographer Executor, and the Orchestrator selects
providers with the Executor as requester.

| Folder | Content |
|---|---|
| `web/temperature-control.html` | Interactive simulation of the temperature-control example (Sec. 7) |
| `web/forklift.html` | Interactive simulation of the shared-tool delivery example in a forklift assembly plant (Sec. 8) |
| `temperature-control/` | Plan, plant, Executors, setup script and offline dry run for Sec. 7 |
| `forklift/` | Plan, plant, Executors, tool lease, setup script and offline dry run for Sec. 8 |
| `web/intent.html` | Intent to Recipe: runs of the intent pipeline on the forklift example, round by round, with the 3D illustration |
| `web/intent-3d.html`, `web/media/intent-3d.mp4` | 3D illustration of the forklift example (interactive Three.js page and 58 s video); sources in `intent/3d/` |
| `intent/` | Intent-to-Recipe pipeline for the forklift example (Translator, Validator, Compiler), Worked Example II of the intent paper |
| `duckcell/` | Duck Cell pages of the TDK 2026 report (A. Gavrilova), deployed separately as [ah-workflow-duckcell.vercel.app](https://ah-workflow-duckcell.vercel.app); see `duckcell/README.md` |

## The web pages

The `web/` folder is a static site (`web/index.html` links both pages). On Vercel, import this repository; `vercel.json` sets `web` as the output directory and no build step is needed.

Open either HTML file in a browser; no server or build step is needed. In each page you act as the scheduler: every button
is a rule instance (A-START, S-ENABLE, S-BIND, S-DONE, A-FINISH, Z-CLOSE, S-FAILBIND, S-FAILINVOKE) that applies in the
current Workflow Session state. The pages show

- the plant (room or plant floor) and which device is being called,
- the Session's Step markings, transition count and stored results ξ,
- the Arrowhead Local Cloud: core systems, Executors and application systems, with the calls of the last transition drawn as arrows,
- live checks of the paper's properties (Lemma 2, the 3|S| + 2|A| bound, progress, and in the forklift case exclusive tool use),
- disturbances that trigger the failure rules (unregistered provider, failed invocation, offline Executor).

## The kits

Python 3 standard library only. Each kit has a `dryrun.py` that runs the plan against the plant with a stand-in
Choreographer, so it can be checked before core systems are set up. See the README in each folder for registration and
run commands against real Arrowhead core systems.

Results of the dry runs:
- temperature control: 11 transitions per period; with a broken switch, S-FAILINVOKE after 9 transitions and the next period starts normally;
- forklift: three concurrent line Sessions, 33 transitions each, the tool granted in request order; with the AGV route blocked,
  the failed Session's tool lease expires and the other lines complete.

## Intent to Recipe

`intent/` is the runnable companion of Worked Example II of *Intent-based Workflow Choreography* (P. Varga, under
review at *Sensors*). An Intent Translator turns an operator's intent for the forklift example into a draft Recipe;
a deterministic Validator applies checks I1–I2 and V1–V9; an accepted Recipe is compiled to a Choreographer plan,
compared with `forklift/plan.json`, and executed with `forklift/dryrun.py --plan`. The Translator is either a set of
stored drafts or Claude through the Anthropic API; two recorded runs with `claude-opus-5-5` are in `intent/runs/`
(run 1: a false accept that motivated check V9; run 2: correct end to end, 3 × 33 transitions in the kit). 
