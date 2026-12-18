# Review of the thesis: editorial decision and reorganisation plan

*Small Language Models for Smart Home Energy Management: Interpreting Household Plans and Configuring an
Optimiser on Local Hardware* (MSc, University of Oulu, Information Processing Science). Version reviewed:
`gateway_body.tex` and `gateway_thesis.pdf` (94 pages), 18 December 2026.

**How the review was run.** This is a simulated panel, not a human examination:

- **Thesis examiner:** a DSR professor, judging fit and contribution.
- **Methodology reviewer:** an expert in evaluating AI systems.
- **Domain reviewer:** an energy-informatics expert in HEMS and MPC.
- **Edge-AI and HCI reviewer.**
- **Devil's Advocate.**

All five seats ran on the same model. Each started in a separate context and could not see the others' reports. They are separate perspectives, not independent examiners, and errors they share may go unnoticed. Before this synthesis I checked the central factual claims against the source:

- **EC1 recall gap:** Gemma 0.83 against Luna 1.00 in Table 5.4, so EC1 fails on recall.
- **Wrong claim in Future research:** the sentence about the "4-billion-parameter model with reasoning" contradicts Table 5.4.
- **Duplicate label:** `tab:devices` is defined twice, at lines 946 and 1978, and the log warns about it.

The panel did not run the sprint-contract checkers or the provenance tooling of the review skill. This is no reviewer calibration (`NOT_CALIBRATED`).

---

## 1. Decision: major revision

All five reviewers recommend **major revision**, and none recommends rejection. The panel agrees that the work is substantial and honestly reported. The main problems are framing and arrangement, not missing effort.

- Little new computation is needed: one ablation run, a criteria verdict table, a charting table for the review, and either device measurements or a narrower SQ3.
- With these fixes, the examiner expects the thesis to move from the middle of the grading scale to good or very good.

### Strengths (consensus)

1. **A clear division of labour, kept throughout.** The model interprets plans and configures the optimiser; the MPC schedules; the deterministic parts decide. The planning pilot (Table 5.2) gives this a real empirical motivation. All reviewers rate it the most transferable idea.
2. **Unusually honest reporting.** The thesis gives:
   - Wilson intervals;
   - CPU/GPU run-to-run variation;
   - the two rules that came from test-plan errors;
   - the spring Configurator advantage that reverses in autumn;
   - rules beating every MPC setting on `residential6`;
   - a calibrated last sentence in the Conclusions.
3. **Strong baselines for SQ2:** default MPC, expert setting frozen on separate weeks, auto-tuner with the same history, and perfect foresight.
4. **A reusable benchmark:** the plans and answer keys (Appendix A) and the tool schemas (Appendix B).
5. **A realistic one-device test (Table 5.8).** Model, EMHASS and probe share four pinned cores. The test found two real deployment bugs: Ollama's thread count, and EMHASS returning the latest solve.
6. **A safe failure path.** With the model off, the gateway keeps the last confirmed plan, and direct commands bypass the model.

---

## 2. Consensus issues (raised by three or more reviewers)

### C1. The evaluation criteria are defined but never judged, and EC1 fails on recall
*(Examiner, Methodology, Devil's Advocate.)*

- §3.5 says each criterion "is reported as met or not met". No section does this.
- Table 5.4 gives these verdicts:

  | Criterion | Result |
  |---|---|
  | EC1, decision accuracy | gap 0.09: met |
  | EC1, item recall | gap 0.17: **not met** |
  | EC1, item precision | gap 0.14: **not met** |
  | EC2 | 9/9: met |
  | EC3 | not run on the final ReAct design |
  | EC4, EC5 | no results |

- §6.1 answers SQ1 positively without saying that EC1 was missed.

**Required:** a table "criterion, threshold, result with interval, source, met / not met / not assessed" at the end of Chapter 5 or at the start of §6.1. Rewrite the SQ1 answer from that table.

### C2. Design principle 2 ("deterministic checks") is not tested on the final design
*(Devil's Advocate CRITICAL C1; Examiner M1; Methodology W2.)*

- The only with/without evidence is the rescoring of stored answers from iteration 2. Before the checker, Gemma already matched Luna on decisions (0.86 each).
- The checker's gain comes from failed answers becoming questions. That counts as correct only when the plan's key says "ask" (Devil's Advocate M4). This is a scoring effect as much as a checking effect.
- The ReAct design has no run without checks, although §3.5 defines that set-up (`Gateway(checks=False)`).
- The backtest gate is never removed either.
- "Close most of the distance between a small and a large model" (§6.1, Conclusions) is not supported.

**Adjudication of the Devil's Advocate CRITICAL:** *validated.* Two other seats raised the same point independently, and the source agrees. It is repairable.

**Required:** run the final Household Assistant without checks on the 22 + 14 plans (cheap, same frozen prompt). Break the checker's effect down by key class:
- stopped unsafe commits;
- failures turned into questions;
- correct commits blocked.

Otherwise, weaken the claim to "turned failed answers into questions in an earlier iteration".

### C3. SQ3 and the "registered evaluation" are announced as part of the study but have no results
*(All five seats.)*

- No household device, energy, money or privacy measurement exists. Every measurement comes from the laptop.
- §6.1 itself defers energy and money.
- Several sentences in present-tense method prose read as completed work:
  - "each run is therefore repeated three times on each device" (§3.5);
  - "repeated on the Raspberry Pi 5 and the mini PC" (§1.3, §3.5);
  - the language-model-without-tools baseline;
  - the one-agent variant;
  - breakdowns by weather and price.
- §5.5 is a protocol inside the results chapter.
- The registry record that the text says is "cited" does not exist yet.

**Required, one of two options:**
- **(a)** Run the `edge_kit` measurement on a Pi 5 with a plug-in meter before submission (the edge-AI reviewer estimates a few days and under EUR 200).
- **(b)** Rescope SQ3 to what was measured. For example: "what time and resource cost does local inference impose on a shared gateway, and when is it acceptable?" Then move EC4, EC5 and §5.5 into a clearly marked protocol (§3.6 or an appendix).

In both cases:
- separate "the pilots did" from "the protocol specifies";
- remove or report the unexecuted baselines (without tools, one agent, factor breakdowns);
- deposit the registry record and cite it, or stop saying it is cited.

*Note on the author's "no status words" rule:* this can be done without words like "not yet". Write "the protocol specifies …" for planned work and the past tense for executed work.

### C4. The scoping review is a method without results
*(Examiner M4, Domain W7, Devil's Advocate M9.)*

- There is no charting table of the 27 included studies, and no synthesis by sub-question.
- §2.1 says the studies discussed in Chapter 2 were read before the search.
- The research gap (§2.5) is not derived from the review.
- 65 of 99 full texts were not retrieved, and there was no snowballing.

**Required:**
- a charting table (role of the language model, assets, model and size, where it runs, checks, baseline, metrics);
- a PRISMA-ScR flow figure;
- a short synthesis per sub-question;
- a research gap derived from these.

If retrieval cannot be finished, call it a "structured narrative review with a documented search" and drop the claim that it is the rigor cycle.

### C5. The text follows the project's history, not the argument
*(Examiner M5, Methodology, Edge-AI.)*

- Chapter 5 opens with three superseded designs (Tables 5.1–5.3) before the evaluated one.
- The abstract and Conclusions put numbers from iteration 3 (0.86 to 0.95) next to final results.
- Chapter 4 cites results before Chapter 5 shows them (for example, "Gemma read such times twelve hours late").

**Required:**
- lead with the final design's results;
- compress iterations 1–4 into a two-page "design evolution" section and move the details to an appendix;
- keep only final-design numbers in the abstract and the Conclusions.

### C6. EC4 is close to certain to pass, so its registration says little
*(Methodology W4, Domain W1, Devil's Advocate M3.)*

- All observed differences fall inside the margin of 0.20 EUR per week.
- On `residential3` and `residential6` the whole perfect-foresight headroom is 0.41 to 0.65 EUR per week.
- The comparator is not established: the auto-tuner itself barely beats the default on two of three houses (no assay sensitivity).
- Only the language-model arm has the backtest gate.
- SQ2 asks "better than", while EC4 tests non-inferiority.

**Required before registration:**
- gate the auto-tuner (same gate, longer window or a penalty on changes);
- scale the margin per house to the headroom, for example 10 % of the gap between default and perfect foresight;
- add the default MPC as a negative control that must fail;
- state the SD behind the power figure of 0.94, and handle serial dependence (block bootstrap);
- state the intersection–union logic instead of Holm;
- align the SQ2 wording with the test.

### C7. Validity of the test plans and answer keys
*(Methodology W3, Devil's Advocate M5/M6, Domain W11.)*

- The 22 plans were inspected repeatedly, two rules came from test errors, some keys changed with the wording, and one annotator wrote all keys.
- The CPU/GPU swing (0.18) is larger than the gap between Gemma and Luna and larger than EC1's margin.
- The 0.64 vs 0.82 difference is also run-to-run variation: the same GPU gave 0.86 elsewhere.

**Required:**
- call the 22 plans "inspected evaluation plans" or report a frozen rerun without the X3/S5 rules;
- report the paired discordant plans;
- have a supervisor or peer key at least the commit/ask decision blind, and report kappa;
- rescore the contested items (A5, A6, X1, X4).

### C8. "Local first" and privacy are assumed, not measured
*(Edge-AI W2/W4, Devil's Advocate M1/M10, Domain W9.)*

- The cloud model costs USD 0.008 for 22 plans and answers in 7 s, against 2 to 4 minutes locally on shared cores.
- That leaves privacy and offline operation as the case for local inference. Neither is measured, and the design still sends the car's state of charge through the maker's cloud.
- EC5's "yearly saving" has no defined counterfactual. Against the MPC saving it passes trivially; against cloud cost local loses.

**Required:**
- a data-flow table of every outbound path;
- the fallback share of the final design (not iteration 3);
- EC5 defined as marginal Wh per plan above gateway idle compared with the cloud cost per plan;
- local-first argued on privacy and availability, not money.

---

## 3. Factual errors to fix (verified or directly quoted)

| Location | Problem | Fix |
|---|---|---|
| §6.4, item 2 (line 3322) | "The 4-billion-parameter model with reasoning matched the cloud model …, the 3-billion-parameter model failed validation on most plans". Table 5.4: Nemotron 4B 12/22 with 7 failed; Ministral 3B 0 failed. Left over from an earlier model set. | Rewrite from Table 5.4 |
| Ch 7 (line 3380) | "Models below about four billion parameters were either too inaccurate or … too slow", but Gemma E2B scored 17/22 at 6.8 s | Correct |
| Abstract (line 69) | The auto-tuner saved "about as much in autumn", but on the main house it saved more (3.35 against 3.00) | "slightly more in autumn" |
| Abstract | "raised it two plans above the cloud model" foregrounds a difference the thesis calls noise | "to the cloud model's level" |
| Abstract | Speed: "considerably longer on a laptop CPU" | Give the 2 to 4 minutes on shared gateway cores |
| Lines 946 / 1978 | `tab:devices` is defined twice, so §2.4.4 points to the wrong table | Rename one, for example `tab:mpcdevices` |
| §5.2 (line 2697) | "the app gave the reason", but the app is not built | "the app output (the answer the app would show)" |
| Table 5.4 | Ministral 8B "0.00 / 0.00", but precision is undefined with no output | "n/a" |
| Table 5.7 | The caption says 22 plans, but the GPU row has 3 | Correct the caption |
| §3.5 vs §4.3 vs §3.6 | It is unclear which solver produced Table 5.4's "Met" column and its costs | Name the solver in every caption |
| Foreword | Dated November 2026 | Update the date |
| Keywords | "multi-agent system", but two agents are built and never interact | Reword |

---

## 4. Points from single reviewers (recommended)

- **Domain**
  - Report the forecast-error model (variance, autocorrelation, bias) and run a sensitivity check. The PV derating hedges exactly this error.
  - Diagnose why rules beat every MPC setting on `residential6`: terminal value at the mean import price, the reserve, or forecast error.
  - Run a sensitivity check of the rankings to the terminal value and to battery wear. State that the 10 kWh battery is virtual for all three houses.
  - Literature: add MPC tuning and calibration (Bayesian optimisation), MPC for buildings (Drgoňa et al. 2020; Killian & Kozek 2016), reinforcement learning for demand response (Vázquez-Canteli & Nagy 2019), and flexibility (Junker et al. 2018). These are the Configurator's real competitors. *(Verify each before citing.)*
  - Add a short paragraph on stakeholders: who can benefit (owners of PV, battery, heat pump and EV on a dynamic tariff), who is outside (tenants, fixed tariffs, people who don't write English plans), and the grid operator's view (synchronised response).
- **Edge-AI**
  - Report clarification F1 and the number of questions per plan. It is promised in §3.5 but never shown.
  - Specify what happens when the household does not answer a question.
  - Report the distribution of lead times of the plans; EC5's 30-minute rule depends on it.
  - Add security (who may send plans, prompt injection) to the threats to validity.
- **Devil's Advocate**
  - Add a non-language-model baseline: an app form with a slot parser for SQ1, and an auto-tuner with hysteresis for SQ2. Or discuss explicitly why they were left out.
  - Name the source of the 20 plans "adapted from an external review".
  - Note that the plans are in English for a German house.
- **Methodology**
  - A transfer check: apply the Configurator's settings, chosen with PuLP, through EMHASS for a few weeks and report whether the systems keep their order.
  - A price-sensitivity run (2022–2023 spot prices) for the year balance.

---

## 5. Proposed reorganisation (synthesis of the five proposals)

The reviewers converge on five moves:
1. Results only in the results chapter; the protocol goes to method or an appendix.
2. The final design first; history condensed.
3. The scoping review shows its results.
4. Chapter 2 is shorter and closer to the argument.
5. A real discussion of the design principles.

Where they differed:
- The domain reviewer wanted the open-source HEMS comparison (Table 2.2) moved to Chapter 4. The examiner wanted it kept in Chapter 2. **Synthesis:** keep a short Table 2.2 in Chapter 2, and put the EMHASS choice as one paragraph of design rationale in Chapter 5.
- The edge-AI reviewer wants to keep the Status column of Table 4.2; the examiner would fold it into the caption. Either is fine.

### Proposed structure (about 75 pages of body, as now)

**1 Introduction** (5 pp)
- 1.1 Background and problem (unchanged, shortened)
- 1.2 Research questions: SQ2 aligned with EC4 (non-inferiority or superiority, pick one); SQ3 rescoped if no device is measured
- 1.3 Approach, contribution (in DSR terms: artifact plus three design principles) and structure

**2 Background and Related Work** (about 10 pp, from 13)
- 2.1 HEMS, MPC and open-source gateways (merges 2.2.1–2.2.3; short Table 2.2)
- 2.2 Configuring and tuning an optimiser safely (2.2.4 plus *new*: MPC tuning, forecast uncertainty, RL and flexibility as alternatives)
- 2.3 Language-model agents for energy management (AI agents, ReAct and LMs in HEMS in about 3 pp; the thesis's own ReAct example moves to Chapter 6)
- 2.4 Small models on local hardware (2.4.1–2.4.5 in about 2 pp; the table on physical, embodied and edge AI shrinks to a paragraph; model-family and device tables move to Chapter 4 or an appendix)

**3 Scoping Review** (*new chapter*, about 6 pp)
- 3.1 Protocol in brief (details to Appendix D)
- 3.2 Selection: PRISMA-ScR flow figure, Table 2.1
- 3.3 Charting table of the 27 included studies
- 3.4 Synthesis by sub-question
- 3.5 Research gap (from the current §2.5, now derived from 3.3–3.4; as a table: gap, evidence, sub-question, how the thesis addresses it)

**4 Research Method** (about 8 pp)
- 4.1 Design science research: cycles, what was done and what the protocol specifies (Table 3.1)
- 4.2 Data (current §3.4 with Figure 3.2; add the forecast-error parameters)
- 4.3 Evaluation of the pilots: systems, metrics, EC1–EC3, solver per experiment
- 4.4 Registered evaluation protocol: EC4 and EC5 with the corrected margin and comparator, the year simulation, and the registry ID (current §5.5 moves here, or to Appendix F)
- 4.5 Threats to validity (add keys and contamination, solver semantics, tariff, run-to-run variation, security)

**5 Artifact Design** (about 13 pp, from 19)
- 5.1 Requirements R1–R6 and the design principles, stated formally and traced: problem or literature, requirement, design element, criterion
- 5.2 Architecture (Figure 4.1)
- 5.3 The optimiser (formulation, EMHASS mapping, rule baselines defined formally) *before the agents, since their outputs are its inputs*
- 5.4 Household Assistant (tools, `plan_schedule`, rules in code)
- 5.5 Configurator (its own section: history summary, backtest, gate, and the auto-tuner specified symmetrically)
- 5.6 Harness, model layer and deployment (merges the current §4.5 Implementation)
- 5.7 Designed parts in brief: Monitor and Explainer in one paragraph, with the designed parts drawn dashed in the figures; the user app and voice design move to Appendix E

**6 Evaluation and Results** (about 13 pp)
- 6.1 Plan interpretation with the final design (current §5.2), with the **no-checks ablation**, clarification F1, discordant pairs and solver named
- 6.2 Configuring the optimiser (current §5.3), per house, with paired weekly differences
- 6.3 Speed and resources on local hardware (current §5.4; device measurements if run)
- 6.4 Design evolution (iterations 1–4 in about 2 pp; Tables 5.2–5.3 and the closed-loop details to Appendix C)
- 6.5 **Evaluation criteria verdicts** (one table, EC1–EC5: met / not met / not assessed)

*Alternative:* the design evolution can stay first (6.1) if it is cut to two pages and clearly labelled as motivation. Most reviewers preferred the final design first.

**7 Discussion** (about 7 pp, from 5)
- 7.1 Answers to the research questions, derived from the verdict table
- 7.2 **Evaluation of the design principles** (new: one table with principle, evidence, verdict supported / partly / not tested)
- 7.3 Comparison with the literature (Michelon, Jonah, Raghavan, El Makroum, Belcak)
- 7.4 Stakeholders and implications for practice (installers, EMHASS users, households)
- 7.5 Limitations

**8 Conclusions and Future Work** (2 pp)
- Conclusions (final-design numbers only)
- Future work, including the industrial transfer cut to a paragraph (the current §6.2 and Table 6.1 go; the HIPE and OPSD-business prototypes are not reported as results)

**Appendices**
- A. Plans and answer keys (as now)
- B. Tool and output schemas (as now)
- C. Earlier design iterations (Tables 5.2–5.3, closed-loop details)
- D. Scoping-review protocol and screening record
- E. EMHASS mapping, deployment and the envisioned user app (Figure 4.6)
- F. Registered evaluation protocol (if not kept in 4.4)
- G. Data flow and privacy table; plan lead times and questions per plan

**What the reorganisation keeps and removes.** It keeps every result. It removes the dependence on the project's history. It gives the knowledge contribution its own place in the evaluation (6.5) and the discussion (7.2). Words move from Chapter 2 (−3 pp) and Chapter 4 (−6 pp) to the new Scoping Review chapter (+6 pp) and the Discussion (+2 pp).

---

## 6. Revision roadmap (suggested order)

| # | Work | Type | Effort |
|---|---|---|---|
| 1 | Fix the factual errors of section 3 | text | hours |
| 2 | Criteria verdict table and SQ1 answer rewritten from it (C1) | text | hours |
| 3 | Separate executed work from protocol; §5.5 to method or appendix; remove or report the unexecuted baselines (C3) | text | 1 day |
| 4 | No-checks ablation of the final ReAct design, checker effect by key class (C2) | run + text | 1 day |
| 5 | Decide SQ3: device measurement with `edge_kit` or rescope SQ3, title and abstract (C3, C8) | decision, then run or text | days |
| 6 | Fix EC4 before registration: gated auto-tuner, margin per house, negative control, IUT; then deposit and cite the registry record (C6) | text + config | 1 day |
| 7 | Charting table of the 27 studies, PRISMA-ScR flow figure, synthesis, research gap (C4) | text | 2–3 days |
| 8 | Reorganise chapters as in section 5 (C5) | text | 2–3 days |
| 9 | Second keyer on the commit/ask decisions, kappa, contested items (C7) | external help | days |
| 10 | Recommended points of section 4 (forecast noise, `residential6`, literature, stakeholders, clarification F1, security) | mixed | as time allows |

Items 1–4 and 6 need almost no new computation and remove the main reasons for "major revision". Item 5 is the one real decision, and it is the author's to make.
