<a href="https://guinerve.github.io/">
  <img src="assets/profile-header.svg" alt="Nicholas Jordan. Power systems, systems engineering and software. Canberra, Australia. The line shows my grid model: a 748 MW generator trips and frequency falls to 49.78 Hz after 2.1 seconds." width="100%" />
</a>

<p align="center">
  <a href="https://guinerve.github.io/"><strong>Portfolio</strong></a>
  &nbsp; · &nbsp;
  <a href="https://www.linkedin.com/in/nicholas-jordan-b23674209/"><strong>LinkedIn</strong></a>
  &nbsp; · &nbsp;
  <a href="mailto:nicholasjn@protonmail.com"><strong>Email</strong></a>
</p>

I'm an engineer who also writes software. I work as a **Graduate Engineer at Brooks Marchant**, on low-voltage switchboards. I have degrees in **renewable energy engineering (Honours)** and **computer science** from the Australian National University.

In my own time I build tools that answer engineering questions. Is a microgrid still protected when it runs on its battery alone? How far does grid frequency fall when a big generator trips? I check each answer against a reference, real data or a physical test, and I publish the limits with the result.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/results-dark.svg">
  <img src="assets/results-light.svg" alt="19 public projects, 10 of them on power and energy. 6 of 6 performance targets met by the prototype my team drop-tested. 5 × 10⁻⁹ pu: largest voltage gap between my power flow solver and pandapower. 0 of 6,598 false matches when dating audio from the hum of the grid." width="100%">
</picture>

## Start here

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Guinerve/protected-dispatch"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-mode-timeline-dark.svg"><img src="assets/hero-mode-timeline-light.svg" alt="Timeline of 96 hours. With all modes allowed, the dispatcher spends 24 hours in a battery-only mode that fails its protection check. With verified modes only, it spends none." width="100%"></picture></a>

**[Is a silent microgrid still protected?](https://github.com/Guinerve/protected-dispatch)**

Four linked tools go from a drawing to a protection check to a dispatch schedule. On a synthetic site, the unrestricted scheduler spent 24 of 96 hours in a mode that fails its protection check. In the model, a change to the breaker settings removed the conflict.

`Python` `power protection` `optimisation`
</td>
<td width="50%" valign="top">
<a href="https://guinerve.github.io/powerflow-playground/"><img src="assets/card-powerflow.jpg" alt="The Powerflow Playground: a one-line diagram of the IEEE 14-bus network at 140% load, coloured by voltage." width="100%"></a>

**[Powerflow Playground](https://github.com/Guinerve/powerflow-playground)** · **[Try it live](https://guinerve.github.io/powerflow-playground/)**

An AC power flow solver that runs in the browser with no power systems library. It keeps each generator inside its reactive limits. Every bus matches pandapower to about 5 × 10⁻⁹ pu.

`TypeScript` `numerical methods` `validation`
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://guinerve.github.io/work/bushfire-suppression-capstone"><img src="assets/card-capstone.jpg" alt="A drop test: paper cups on the ground in a grid, with water in them showing where the load landed." width="100%"></a>

**[Bushfire suppression device](https://guinerve.github.io/work/bushfire-suppression-capstone)**

I led a team of five from a client's question to a tested prototype: 23 traced requirements, seven concepts, and three rounds of printing and drop tests. The final device met all six performance targets. High Distinction for my individual component.

`systems engineering` `CAD` `3D printing` `testing`
</td>
<td width="50%" valign="top">
<a href="https://github.com/Guinerve/grid-clock"><img src="assets/card-grid-clock.jpg" alt="Two grid frequency traces that lie on top of each other: the mains reference and the hum recovered from a phone recording." width="100%"></a>

**[grid-clock](https://github.com/Guinerve/grid-clock)**

Mains hum in a recording follows grid frequency, so it can show when the recording was made. On 130 real clips, grid-clock placed 44 correctly and none wrongly. It reported the other 82 as too weak to score.

`Python` `signal processing` `real data`
</td>
</tr>
</table>

## More projects

Each one has tests and a README that states its limits.

**Power and energy**

| Project | What it does |
| :--- | :--- |
| **[faultline](https://github.com/Guinerve/faultline)** | Checks breaker coordination in every operating mode of an inverter-based microgrid. Reproduces a published Australian case where the battery shuts down before the breaker trips. |
| **[boardcheck](https://github.com/Guinerve/boardcheck)** | Drafts temperature-rise records for switchboards, and refuses when the calculation method does not apply. A personal project with synthetic and public data only. |
| **[hushgrid](https://github.com/Guinerve/hushgrid)** | Schedules generators, solar and a battery for a remote site with a mixed-integer optimiser. Tested against a published Sandia study. |
| **[Why the lights stay on](https://github.com/Guinerve/why-the-lights-stay-on)** | Shows what holds grid frequency up after a generator trips. Compared with the 2019 Kogan Creek trip, and shows the 0.17 Hz it misses by. **[Live](https://guinerve.github.io/demos/why-the-lights-stay-on/)** |
| **[nem-mcp](https://github.com/Guinerve/nem-mcp)** | Gives AI assistants live data from Australia's electricity market. |
| **[nem-pulse](https://github.com/Guinerve/nem-pulse)** | A daily market dataset that updates itself and reconciles with AEMO's prices. |
| **[carbon-aware-au](https://github.com/Guinerve/carbon-aware-au)** | Holds a job until the local grid is cleaner. A replay showed that a fixed threshold is the wrong policy. |

<details>
<summary><strong>Data, AI and everyday tools</strong> (9 projects)</summary>
<br>

| Project | What it does |
| :--- | :--- |
| **[Calibration Atlas](https://github.com/Guinerve/calibration-atlas)** | Tests how well 11,881 prediction market prices forecast real events. **[Live](https://guinerve.github.io/calibration-atlas/)** |
| **[Hansard, by meaning](https://github.com/Guinerve/hansard-semantic)** | Searches parliamentary energy debates by meaning, inside the browser. **[Live](https://guinerve.github.io/demos/hansard-semantic/)** |
| **[ember](https://github.com/Guinerve/ember)** | Bushfire spread on real terrain west of Canberra. **[Live](https://guinerve.github.io/demos/ember/)** |
| **[leakguard](https://github.com/Guinerve/leakguard)** | A linter that finds lines where test data can leak into a model. |
| **[cite-check](https://github.com/Guinerve/cite-check)** | Checks that the sources in a report say what the report claims. |
| **[coherence-scanner](https://github.com/Guinerve/coherence-scanner)** | Finds linked market prices that break the rules of probability. |
| **[Quiet Signal](https://github.com/Guinerve/quiet-signal)** | Ranks unusual device summaries for human review. Synthetic data only. |
| **[Cat Compass](https://github.com/Guinerve/cat-compass)** | A cat care app with feeding plans you can trace to their sources. **[Live](https://guinerve.github.io/cat-compass/)** |
| **[termrescue](https://github.com/Guinerve/termrescue)** | Repairs a terminal after an SSH session drops. Tested on Windows, macOS and Linux. |

</details>

**Also live:** [IQdle](https://iqdle.pages.dev/), a daily puzzle game I run, and [Pensum](https://github.com/Guinerve/pensum-releases/releases/latest), an early desktop worklog for macOS and Windows.

## Experience and education

**Graduate Engineer, Brooks Marchant Industries** · November 2026 to now<br>
I prepare switchboard shop drawings, check designs against consultant documents and AS/NZS 61439, and support factory inspection and testing.

**Engineering placement, MissingSchool and Robots4Good** · February to April 2026<br>
I designed and costed [three classroom systems](https://guinerve.github.io/work/hyflex-classroom-systems) for remote students, and [diagnosed and repaired school telepresence robots](https://guinerve.github.io/work/robots4good-fleet).

**Australian National University**<br>
Bachelor of Engineering (Honours), Renewable Energy Systems major<br>
Bachelor of Science, Computer Science major and Physics minor

## What I work with

| | |
| :--- | :--- |
| **Engineering** | Requirements and verification, trade studies, test plans, power flow, protection coordination, CAD, KiCad, 3D printing |
| **Software** | Python, TypeScript, React, FastAPI, SQL, Docker, GitHub Actions |
| **Data and AI** | Optimisation, scikit-learn, model evaluation, retrieval, local language models, MCP servers |

## Get in touch

I'm always happy to talk about power systems, energy software and engineering tools. Email **[nicholasjn@protonmail.com](mailto:nicholasjn@protonmail.com)** or message me on **[LinkedIn](https://www.linkedin.com/in/nicholas-jordan-b23674209/)**.
