# Duck Cell

Interactive simulations of the rubber-duck production cell of the TDK 2026 report
*Intent-Driven Workflow Generation for Dynamically Reconfigurable Manufacturing Systems* (Anna Gavrilova, BME).
Deployed as its own Vercel project, **ah-workflow-duckcell** (https://ah-workflow-duckcell.vercel.app).

| Folder | Content |
|---|---|
| `public/` | The static site: `index.html`, `duck-cell.html`, `duck-orders.html` |
| `duck-cell/` | Expert tier X01–X12: page template, station model (`model.js`), scenarios and traps (`scenarios.json`), `build.py`, `test.js` |
| `duck-orders/` | Orders across stations and sessions (O1–O3): page template, extended model, `make_orders.py`, `orders.json`, `build.py`, `test.js` |

Build the pages with `python3 duck-cell/build.py` and `python3 duck-orders/build.py` (both write into `public/`),
and check the models with `node test.js` in each folder.

On Vercel: import this repository as a new project named `ah-workflow-duckcell`, set **Root Directory** to `duckcell`,
Framework Preset "Other", no build command. `duckcell/vercel.json` sets `public` as the output directory.
