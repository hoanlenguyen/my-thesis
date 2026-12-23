# Scoping review: charting of the 27 included studies

Prepared on 22 December 2026 in ARS `academic-paper` `lit-review` mode. The review form is a scoping review (the author's choice). ARS has no separate scoping-review mode, so the protocol (`docs/slr_protocol_prisma_p.md`) and the PRISMA-ScR checklist stay with the author.

The fields follow the protocol's extraction form ("Data items"). The thesis text was not changed.

## Full-text update (23 December 2026)

Tables 2.7 to 2.9 of the thesis replace Tables A and B below where they differ. For those tables, the arXiv versions of 26 studies were searched for the models, hardware, checks and results; they were not read from start to end. S07 has no arXiv version and rests on its abstract and screening note. An NR below means only that the abstract and the screening note do not say. What the full texts corrected or added:

- **S02:** the pruned models are Qwen3-4B, Qwen3.5-4B, Qwen3.5-9B and Qwen3.6-35B-A3B, so not all have 4B to 9B parameters.
- **S01:** DeepSeek-R1-Distill-Qwen-7B at the edge, 14B or 32B in the cloud.
- **S05:** the 3.2% cost reduction is against the study's own first round (1.218 to 1.179); the rule-based controller is still cheaper (1.125).
- **S06:** 98.1% of goals achieved, 95.9% factual accuracy, 35.6 s mean response time; the evaluated model is not named.
- **S09, S18:** gpt-oss-120b, and Llama-3.3-70B, Qwen-3-32B and gpt-oss-120b, all through the Cerebras cloud API.
- **S12:** 5.5 to 6.3 s per query holds for the 0.5B model on 4 CPU cores; the 1.5B model takes about 10 s.
- **S13:** 88% is the average over difficulty levels of the best agent; at the hardest level it is 78.8%.
- **S14:** only the GPT models mostly gave valid routines; Llama 2 gave none.
- **S15:** about 5.3 s per request on a Jetson Orin Nano.
- **S17:** 195 ms and 3.8 W on a Raspberry Pi 4.
- **S19:** GPT-3.5, GPT-4 and Llama 2; the user study ran in a test home, so not every evaluation is simulated.
- **S20:** the language model is not named.
- **S22, S26:** a GPT model through the OpenAI API, and Gemini 2.5 Flash through OpenRouter.
- **S24:** a further strategy that calls the model at run time reached 190% of the baseline profit, at a high API cost.
- **S25:** best average accuracy 0.64; the authors judge prompting alone inadequate.

## Read scope and limits (first version, 22 December 2026)

- **What was read.** For each study: the abstract (`prototypes/slr/fulltext/input/included_ta.csv`) and the full-text screening note (`ft_review_sheet.csv`). The screening note gives the reason for inclusion with page and section locators. It was written by the two AI reviewers and checked by the author.
- **What was not read.** The full texts. They are in `data/raw/` on the author's computer, which is not in this cloud session.
- **How gaps are marked.** **NR** means "not reported in the abstract or the screening note". It does not mean "not reported in the study". Every NR cell needs a check against the full text.
- **Not assessed.** Method weaknesses are not assessed (read scope: abstract only). Study quality is not appraised: the protocol amendment of 11 December 2026 dropped appraisal, in line with scoping-review practice.
- **Bibliographic data.** Verified on 22 December 2026 against Crossref (the 11 studies with a DOI) and the arXiv API (26 studies; S07 has no arXiv version). The arXiv check matched titles and author lists. Where a version of record exists, cite it rather than the preprint.

## Search and selection (from thesis Table 2.1)

- **Identification:** Scopus, ScienceDirect and arXiv searched on 11 November 2026 (863 records, 729 after removing duplicates). A supplementary arXiv search on 24 November 2026 added 171 records (149 new).
- **Screening:** title and abstract screening included 99 records: 88 from the database search and 11 from the supplementary search.
- **Eligibility:** 99 full texts were sought and 65 were not retrieved. Of the 34 assessed, 27 were included and 7 excluded.
- **Included:** 27 studies, charted below.

## Coverage distribution advisory

DISTRIBUTIONAL_SKEW_ADVISORY:
- Dimension: methodological distribution
- Concentration: system design with computational or simulated evaluation = 27/27 (100%). Three studies add a user study or survey (S04, S14, S19), one of them in a test home (S19). No study reports a field deployment in occupied homes, as far as the abstracts and screening notes show.
- Advisory: this is a coverage-distribution signal, not a defect. Consider whether the review should say that the evidence base is simulation-based.
- Search response: no expansion; the inclusion criteria require an evaluated system.

The other dimensions stay below the 70% threshold:
- **Time:** 2026 = 16/27 (59%); 2025 = 9/27; 2024 = 2/27.
- **Venue:** preprint only, with no version of record = 16/27 (59%).

Geography is not reported consistently in the abstracts, so it is not assessed.

## Charting table A: role of the language model, optimiser, model and checks

SQ is the primary sub-question; a sub-question in brackets is secondary. Model names and sizes are as the study reports them.

| ID | Study (version of record where one exists) | SQ | Role of the language model | Optimiser or controller | Assets and setting | Model; where it runs | Checks, clarification, fallback |
|---|---|---|---|---|---|---|---|
| S01 | Farzaneh & Simeone (2026), arXiv 2607.26865 | SQ3 | ReAct agent at the edge that defers uncertain actions to a cloud model | None | No energy task: GSM8K, HotpotQA, MBPP, household-robot planning. Included by the author's override as SQ3 background | On-device LLM with a cloud model; model names NR | Convergence probe stops on-device reasoning; perplexity-based deferral to the cloud, calibrated with finite-sample guarantees |
| S02 | Zhang, Patil, Lange & Aleem (2026), arXiv 2609.17515 | SQ3 | Tool calling: requests to smart-home device actions | None | Smart-home devices; no energy objective | Four LLMs of 4B, 4B, 9B and 35B (dense, hybrid, MoE), pruned then fine-tuned; where they run NR | NR |
| S03 | Masood, Vasisht & Gupta (2026), arXiv 2611.00610 | SQ3 (SQ1) | Typed decisions (room, device, operation) from commands; memory of preferences | None | Smart-home devices; no energy objective | Local 4B decision model; fully local | Actions drawn from the device registry, so always valid; confidence-based abstention |
| S04 | Huang, Shen, Ma & Zheng (2026), *IEEE Transactions on Mobile Computing, 25*(7), 9505-9520 | SQ3 (SQ1) | Commands to device action plans; personalisation | None | Smart-home devices; no energy objective | HomeLLaMA, an on-device SLM (fine-tuned LLaMA3-8B per screening note), taught by cloud LLMs | PrivShield: optional cloud service for less-sensitive queries when the local answer is unsatisfactory |
| S05 | Zaregarizi & Yavari (2026), *Proceedings of the 2026 ACM Sustainability Week*, 361-364 | SQ2 | Writes the reward function and its weights for a DRL controller, in three refinement rounds | Soft Actor-Critic (DRL), CityLearn v2 | Grid-interactive buildings; occupant comfort by demographic group | Gemini API (cloud) | Equity index as feedback between rounds |
| S06 | Jung (2026), *SoftwareX, 34*, 102633 | SQ1 | Control agent schedules and sets devices; analysis and knowledge agents; 36 tools | NR (no optimiser in abstract) | Home devices; real household consumption data | LLM; name and location NR | Self-consistency classifier routes queries to agents |
| S07 | Demirel et al. (2026), *2026 IEEE SusTech*, 1-8 | SQ2 (SQ3) | Meta-policy: selects one RL controller or weights their actions | PPO, SAC, DDPG, A2C controllers | Residential heat pump; prices, forecasts, comfort | Mistral-7B, Llama-3.1-8B (local per screening note), DeepSeek-Chat, GPT-4.1 | Decoding settings (temperature, nucleus sampling) chosen to avoid response errors |
| S08 | Jonah, Moses, Babatunde, Ajao-Olarinoye & Bammeke (2026), arXiv 2607.04569 | SQ1 | ReAct tool-calling agent turns requests into schedules for several appliances | None in the loop; MILP as benchmark | Appliances, PV, half-hourly Octopus Agile prices, weather, demand | Five backends, including Claude Sonnet 4.6, Qwen-3 and GPT-4o-mini | Reports fabricated schedules and invalid commitments; recommends an independent deterministic feasibility validator before actuation |
| S09 | El Makroum, Zwickl-Bernhard, Kranzl & Auer (2026), *2026 22nd EEM*, 1-6 | SQ1 | HEMS agent assesses aggregator requests and calls a battery optimiser | MILP battery optimiser | Home battery; aggregator demand response | NR | Prosumer approves before the schedule runs (screening note) |
| S10 | Lim, Li & Stein (2026), *Proceedings of ICMI 2026*, 472-476 | SQ3 (SQ1) | Intent-aware routing of commands; Chain-of-Draft for interpretation; preference learning | None | Smart-home devices; no energy objective | Local Llama 3.2-3B (screening note) | NR |
| S11 | Jung (2026), arXiv 2610.00073 | SQ1 | HEMS sets device schedules and settings from requests (evaluated system) | NR | Home devices; 16 scenarios | GPT-4o-mini (cloud) | LLM-as-judge scoring, validated against three human coders |
| S12 | Birkmose, Reece, Norvin, Bjerva & Zhang (2025), arXiv 2502.12923 | SQ3 | Intent and slot detection to Home Assistant JSON actions, plus a reply | None | Smart-home devices; no energy objective | Fine-tuned Qwen 0.5B and 1.5B; CPU-only edge hardware; 16-, 8- and 4-bit | NR |
| S13 | Michelon, Zhou & Morstyn (2025), *e-Energy '25*, 590-602 | SQ1 | Turns household answers into well-formatted HEMS parameters through a dialogue | HEMS that takes the parameters | Household energy resources, house and user needs | Mistral-7B (screening note) | ReAct and few-shot prompting; the dialogue asks the user again |
| S14 | Giudici, Sironi, Villa, Scherini & Garzotto (2025), arXiv 2505.02802 | SQ1 | Commands to Home Assistant automation routines (JSON) | None | Home Assistant devices; "green" prompts | GPT models and Llama | NR (syntax errors reported) |
| S15 | Choi, Jung & Kim (2025), *UIST Adjunct '25*, 1-3 | SQ3 | Raw audio to intent and device actions; detects events such as falls | None | Smart-home devices for elderly users; no energy objective | Qwen2.5-Omni 3B on a Jetson board (screening note) | NR |
| S16 | He & Jazizadeh (2025), arXiv 2512.25055 | SQ1 | Building energy management agent: device control, scheduling, energy analysis, cost prediction | NR | Four residential energy datasets | GPT-4o (screening note) | NR |
| S17 | Gupta & Haider (2025), *IEEE IPCCC 2025*, 1-2 | SQ3 | Voice commands to lighting actions, with a learned lighting policy | Deep Q-Network | Smart-home lighting | 1-bit Llama-3.2-1B on a Raspberry Pi 4 | Learns from manual overrides |
| S18 | El Makroum, Zwickl-Bernhard & Kranzl (2026), *Results in Engineering, 29*, 109857 | SQ1 | Orchestrator and three specialist agents (ReAct) schedule appliances from requests; deadlines from a calendar | None in the loop; MILP as benchmark | Appliances; Austrian day-ahead prices | Three open-source models, including Llama-3.3-70B | NR |
| S19 | King, Yu, Lee & Julien (2024), *Proceedings of the ACM on IMWUT, 8*(1), 1-38 | SQ1 | Under-specified goals ("make it cozy") to device actions and routines | None | Smart-home devices; energy only as one goal ("help me save energy") | NR | NR |
| S20 | Wu et al. (2026), arXiv 2608.08691 | SQ1 (SQ2) | Agent selects and personalises household device plans and asks residents to authorise them | MPC and MILP plans | Household devices; EnergyPlus models of Tianjin and Berlin; grid flexibility events | NR | Resident authorisation before execution |
| S21 | Shioda, Terashima & Nagai (2026), arXiv 2607.12856 | SQ2 (SQ3) | Upper-level scheduler sets hourly heat-pump setpoints | Compared with DP, MPC and DQN | Office building with thermal storage (not residential) | gpt-oss-20b after reinforcement fine-tuning (open weights); GPT-5; GPT-4o | Verifier-based rewards from dynamic programming |
| S22 | Bhatt, Lin, Amos, Salim & Hu (2026), arXiv 2606.22911 | SQ2 | Sets zone heating and cooling setpoints, using a building knowledge graph and recent history | Compared with standard and LLM-based controllers | Five-zone office, EnergyPlus (not residential) | NR | NR |
| S23 | Zhong et al. (2026), arXiv 2603.26050 | SQ2 (SQ3) | Fine-tuned LLM generates feasible-action masks for an RL agent | Masked value-based RL | Seven-zone office HVAC, calibrated simulator (not residential) | Fine-tuned Llama-3-8B (screening note) | Masks restrict actions to plausible subsets |
| S24 | Purnananda, Wruck & Guo (2026), arXiv 2602.07275 | SQ2 | Writes and repairs Python control policies (mutation operator in a program search) | Rule-based policies found by the search | Residential EV charging and V2G, EV2Gym; NSW household data | GPT-4o (screening note) | Prompt-evaluation-repair loop |
| S25 | Sanguinetti et al. (2025), arXiv 2503.21360 | SQ1 | Italian appliance preferences to formal optimisation constraints | Optimiser of a renewable energy community (not run) | Home appliances in a renewable energy community, Italy | Several LLMs available for Italian; names NR | NR |
| S26 | Sommer et al. (2025), arXiv 2501.19340 | SQ2 | Proposes, codes and refines battery control logic from system feedback | Generated rule-based policy; LP optimum as benchmark | Residential PV, battery, demand, dynamic prices | NR | Iterative refinement from simulated feedback |
| S27 | Mongaillard et al. (2024), arXiv 2407.00476 | SQ1 (SQ3) | Three agents: request to optimisation problem, its parameters, and its solution | Optimisation problem chosen from a candidate set | EV charging | Llama 3 8B, run locally with Ollama (screening note) | NR |

## Charting table B: evaluation and results

Results are as the abstracts report them. Numbers are not comparable across studies: the tasks, metrics and baselines differ.

| ID | Data and size | Baselines | Metrics | Main result (as reported) | Code or data |
|---|---|---|---|---|---|
| S01 | Four ReAct benchmarks | Thought calibration only; deferral only | Reward, cloud-call rate, thinking compute | 43-65% less thinking compute than deferral-only, with certified reward and cloud-call rate | NR |
| S02 | More than 19,500 instances from HomeBench, HAR, SHTC | Unpruned models | Accuracy by action component and complexity | Dense models have narrow safe pruning regions; MoE models tolerate more; aggressive pruning causes over-refusal | NR |
| S03 | Trek-Base, Trek-Robust, Trek-Memory (extended HomeBench) | Fine-tuned Qwen3.5-4B | Accuracy, latency, memory | 85.3% vs 69.8% on Trek-Robust; 75.6% vs 42.5% on memory-dependent requests | NR |
| S04 | DevFinder, 100 commands; user study (M = 100) | NR | DRS, latency, privacy | Personalised service with better privacy (no single figure in abstract) | NR |
| S05 | Four occupant profiles from ASHRAE Thermal Comfort Database II (13,440 votes); 15 runs | Initial reward rounds | Satisfaction, Comfort Equity Index, energy cost | By round 3, satisfaction +17.6% to +567% across groups; energy cost -3.2% | NR |
| S06 | Real household consumption data; LLM-simulated users, 105 runs (screening note) | NR | 23 metrics: goal, accuracy, latency, interaction | Demonstrations (no single figure in abstract) | Open source |
| S07 | Building simulation testbed | Standalone PPO, SAC, DDPG, A2C | Reward, validity, latency, cost | Up to 5.1% higher mean reward than the best standalone RL | NR |
| S08 | 12 tariff days, more than 1,100 runs, a 7-day rolling deployment | MILP oracle, off-peak timer, rule policies | Cost, scheduling success, constraint compliance, latency | Over 7 days, the agents capture 96.7-98.0% of the savings between an off-peak timer and the MILP oracle | GitHub and live demo |
| S09 | Six scenarios (proof of concept) | NR | Latency, tokens | Interactions complete in under 12 s | Open source |
| S10 | 90 commands (screening note) | LLM-based assistants in the same small-model setting | Accuracy, latency, preference consistency | 86.7% on direct commands; latency up to 3x lower; 88% vs 52.5% preference consistency | NR |
| S11 | 970 dialogues: 16 scenarios, 5 personas, 4 configurations | Four configurations, from a vanilla LLM to a multi-agent HEMS | 23 metrics; LLM-as-judge (12 of 15 metrics ICC >= 0.73 with human coders) | The framework separates the four configurations | NR |
| S12 | Synthetic data; noisy human prompts; out-of-domain intents | Quantisation levels | Accuracy, BERTScore, latency | 80-86% accuracy on noisy and out-of-domain prompts; 5-6 s per query; 4-bit loses device-service accuracy | NR |
| S13 | LLM-simulated users of varying expertise; 20 tests per difficulty level (screening note) | Same LLM without ReAct and/or few-shot | Parameter retrieval accuracy | 88% average parameter retrieval accuracy | NR |
| S14 | 40 commands; user study (N = 56) | Rule-based counterpart (user study) | JSON validity, latency, user ratings | Mostly valid JSON, with syntax errors; users found it engaging | NR |
| S15 | 300 samples (screening note) | NR | Intent accuracy | 98% intent accuracy (screening note); 3-page paper | NR |
| S16 | 120 queries x 4 residential datasets | NR | Accuracy, latency, cost; ANOVA | Device control 86%, memory 97%, scheduling 74%, energy analysis 77%, cost estimation 49% | NR |
| S17 | Two-household simulation | Rule-based lighting; 2-bit and full-precision models | Energy saving, latency, accuracy, satisfaction | 32% energy saving vs rules; under 200 ms on a Raspberry Pi 4; 92% task accuracy; 2-page paper | NR |
| S18 | Austrian day-ahead prices; 75 runs (screening note) | MILP optimum | Optimality, tokens, time | Llama-3.3-70B matches the MILP cost in all scenarios; the other models handle single appliances only | Open source |
| S19 | Survey (20 people, screening note); user study (7 people) | NR | Relevance, latency, JSON validity, user experience | LLMs reason creatively but show failure patterns | NR |
| S20 | EnergyPlus, Tianjin and Berlin; 584 human role-play judgements | Conventional controllers; agent baselines | Simulated authorisation, event-window energy, capacity commitment | Highest simulated authorisation and lowest event-window energy in both regions; simulator error 5.3 points | GitHub; human data released |
| S21 | Simple office thermal-storage benchmark; 30 training prompts | DP optimum, MPC, DQN, no-storage | kg CO2 | Fine-tuning reduces emissions from 70.5 to 61.2 kg CO2 (DP optimum 60.8); GPT-4o is worse than no storage | NR |
| S22 | Six climate-season scenarios | Standard and LLM-based controllers | Energy, PMV, latency, cost; TOPSIS | Best energy-comfort trade-off in all six scenarios | NR |
| S23 | Simulator calibrated with sensor and occupancy data of a 7-zone office | DQN, vanilla RL, vanilla LLM | PPD, daily HVAC energy | PPD 7.30% (-39.1% vs DQN, -53.1% vs vanilla LLM); 140.90 kWh per day | NR |
| S24 | EV2Gym; NSW household data | Baseline policy | Profit, comfort, safety | Hybrid prompting reaches 118% of the baseline profit | NR |
| S25 | Pilot dataset of Italian requests (26 utterances per screening note) | Zero-, one- and few-shot | ChrF, accuracy | Baseline performance for the task | Dataset and code released |
| S26 | Seven simulated days | LP optimum; no battery | Net profit | Up to 6.20 EUR vs -10.70 EUR without a battery, close to the LP optimum | NR |
| S27 | Database of EV-charging voice requests (800 per screening note) | Prompting variants | IRA, AROL | A larger set of candidate problems can lower performance | Open source |

## Literature matrix (study x sub-question)

"main" marks the primary sub-question and "x" a secondary one.

| Study | SQ1 plans to requirements | SQ2 configure optimiser or controller | SQ3 local or small model | Energy objective |
|---|---|---|---|---|
| S01 Farzaneh & Simeone | | | main | no |
| S02 Zhang et al. | | | main | no |
| S03 Masood et al. | x | | main | no |
| S04 Huang et al. | x | | main | no |
| S05 Zaregarizi & Yavari | | main | | yes |
| S06 Jung (HEMA) | main | | | yes |
| S07 Demirel et al. | | main | x | yes |
| S08 Jonah et al. | main | | | yes |
| S09 El Makroum et al. (CDR) | main | | | yes |
| S10 Lim et al. | x | | main | no |
| S11 Jung (framework) | main | | | yes |
| S12 Birkmose et al. | | | main | no |
| S13 Michelon et al. | main | | | yes |
| S14 Giudici et al. | main | | | partly |
| S15 Choi et al. | | | main | no |
| S16 He & Jazizadeh | main | | | yes |
| S17 Gupta & Haider | | | main | yes |
| S18 El Makroum et al. (HEMS) | main | | | yes |
| S19 King et al. | main | | | partly |
| S20 Wu et al. | main | x | | yes |
| S21 Shioda et al. | | main | x | yes |
| S22 Bhatt et al. | | main | | yes |
| S23 Zhong et al. | | main | x | yes |
| S24 Purnananda et al. | | main | | yes |
| S25 Sanguinetti et al. | main | | | yes |
| S26 Sommer et al. | | main | | yes |
| S27 Mongaillard et al. | main | | x | yes |
| **Count (main / all)** | **12 / 15** | **7 / 8** | **8 / 13** | **19 yes, 2 partly, 6 no** |

## Identified gaps

Each gap is bounded by what was read: the 27 abstracts and full-text screening notes. A check of the full texts may change any of them.

1. **No local SLM coupled to an optimiser for household plans.** Two kinds of study exist, and they do not overlap:
   - The local and small-model studies (S02, S03, S04, S10, S12, S15) translate device commands, with no energy objective.
   - The studies that link plans to an optimiser (S08, S09, S13, S18, S20, S25) use cloud or larger models, or their model is NR. S18 reached the MILP cost only with Llama-3.3-70B.

   The nearest prior work is S27 and S13. S27 uses Llama 3 8B run locally with Ollama to turn EV-charging requests into optimisation problems. S13 uses Mistral-7B to turn household answers into HEMS parameters. Neither runs the model on a household gateway together with the optimiser, as far as the abstracts show.
2. **No language model tunes an MPC's parameters from the house's history.** The SQ2 studies have the model do other jobs:
   - write rewards (S05);
   - choose among RL controllers (S07);
   - set setpoints directly (S21, S22);
   - mask actions (S23);
   - write control code (S24, S26);
   - choose among MPC and MILP plans (S20).

   None sets parameters such as PV derating or a battery reserve for an existing MPC and backtests them, as far as the abstracts and notes show.
3. **The costs of running a model locally are rarely measured together.** Latency is common (S03, S10, S12, S17). Energy use of the model appears only in S17, on a Raspberry Pi 4 with a 1-bit 1B model, for lighting. Privacy is argued (S03, S04, S10) but not quantified with a common measure. No study weighs time, energy, money and privacy against the saving, as SQ3 asks.
4. **Evaluations are simulated, often with LLM-simulated users.** Nearly every study evaluates only in simulation or on benchmarks (see the advisory); S19 adds a test home. Four use language models as users or judges (S06, S11, S13, S20); only S20 and S11 validate them against human judgements. No study reports a test on plans written by real households.
5. **Deterministic checks are argued for but seldom built and tested.** S08 concludes that every schedule should pass an independent feasibility validator. S03 (registry-anchored actions, abstention), S01 (calibrated deferral) and S04 (privacy-filtered cloud fallback) build guards for device control. No study tests a checker with a cloud fallback for optimiser requirements.

## Annotated bibliography

The entries share these fields, so they are given once here:
- **Quality:** not appraised (scoping review; protocol amendment of 11 December 2026).
- **Method weaknesses:** not assessed (read scope: abstract only, plus the full-text screening note).
- **Type:** journal article, conference paper or preprint, as cited.

**S01.** Farzaneh, A., & Simeone, O. (2026). *Think short, defer smart, act, and repeat: Calibrated reasoning and uncertainty-aware deferral for edge LLM agents* (arXiv:2607.26865). arXiv. https://doi.org/10.48550/arXiv.2607.26865
- **Method:** a calibrated stop-and-defer framework for ReAct agents, evaluated on four benchmarks.
- **Key findings:** 43-65% less on-device reasoning compute, with guaranteed reward and cloud-call rate.
- **Relevance:** SQ3 background. This is the only included study that calibrates when a local agent should hand over to a cloud model, the design question of this thesis's cloud fallback.
- **Potential use:** Section 2.4 (SLMs and fallback); discussion of the fallback design.

**S02.** Zhang, C., Patil, V., Lange, H., & Aleem, U. (2026). *What breaks under pruning in smart homes, and when? Evaluating LLM degradation across architectures and task complexity* (arXiv:2609.17515). arXiv. https://doi.org/10.48550/arXiv.2609.17515
- **Method:** pruning and fine-tuning of four LLMs of 4B to 35B, with more than 19,500 test instances.
- **Key findings:** dense models degrade sharply beyond a narrow safe region; MoE models tolerate more pruning; grounded details are lost before intent.
- **Relevance:** SQ3. Shows how far a model can be shrunk for home tasks.
- **Potential use:** Section 2.4 (model size and compression).

**S03.** Masood, M., Vasisht, D., & Gupta, I. (2026). *Trail: Accurate local smart home control using decision models* (arXiv:2611.00610). arXiv. https://doi.org/10.48550/arXiv.2611.00610
- **Method:** a fully local framework that makes typed decisions from the device registry, evaluated on three Trek datasets.
- **Key findings:** 85.3% vs 69.8% accuracy against a fine-tuned 4B baseline on robustness tests; abstains when unsure.
- **Relevance:** SQ3 and SQ1 checks. Constraining the output space to valid actions parallels the thesis's checker.
- **Potential use:** Section 2.4; design rationale for the checker.

**S04.** Huang, X., Shen, L., Ma, Z., & Zheng, Y. (2026). Toward privacy-preserving and personalized smart homes via tailored small language models. *IEEE Transactions on Mobile Computing, 25*(7), 9505-9520. https://doi.org/10.1109/TMC.2026.3654976
- **Method:** an on-device SLM taught by cloud LLMs, plus a privacy-filtered cloud fallback, evaluated on a 100-command benchmark and a user study.
- **Key findings:** personalised service with better privacy than cloud assistants.
- **Relevance:** SQ3. The closest published design to "local first, cloud only as fallback".
- **Potential use:** Sections 2.4 and 2.5; discussion of privacy under SQ3.

**S05.** Zaregarizi, S., & Yavari, K. (2026). OccuReward: LLM-guided occupant-centric reward shaping for demographic equity in grid-interactive buildings. In *Proceedings of the 2026 ACM Sustainability Week* (pp. 361-364). ACM. https://doi.org/10.1145/3765611.3813759
- **Method:** Gemini writes and refines DRL reward functions in CityLearn over 15 runs.
- **Key findings:** comfort equity improves and cost falls by 3.2%, but disparities persist.
- **Relevance:** SQ2. The language model configures a controller offline rather than acting at every step, as the thesis's Configurator does.
- **Potential use:** Section 2.4 (configuring controllers).

**S06.** Jung, W. (2026). Multi-agent home energy management assistant (HEMA). *SoftwareX, 34*, 102633. https://doi.org/10.1016/j.softx.2026.102633
- **Method:** an open-source multi-agent conversational HEMS with 36 tools, evaluated with LLM-simulated users.
- **Key findings:** supports analysis, education and device control in multi-turn dialogue.
- **Relevance:** SQ1. Already cited in the thesis.
- **Potential use:** Sections 2.4 and 2.5.

**S07.** Demirel, G., Fernengel, N., Butt, H., Rapp, N., Förderer, K., & Hagenmeyer, V. (2026). Large language model guided reinforcement learning for heat pump control in smart buildings. In *2026 IEEE Conference on Technologies for Sustainability (SusTech)* (pp. 1-8). IEEE. https://doi.org/10.1109/SUSTECH67720.2026.11536607
- **Method:** an LLM meta-policy over four RL controllers for a residential heat pump, comparing 7-8B local models with cloud models.
- **Key findings:** up to 5.1% higher reward than the best RL controller alone; decoding settings matter for valid responses.
- **Relevance:** SQ2 and SQ3. Compares small local models with cloud models on the same controller-configuration task.
- **Potential use:** Section 2.4; discussion of SQ2.

**S08.** Jonah, S., Moses, Q., Babatunde, A., Ajao-Olarinoye, M., & Bammeke, D. (2026). *LLMs for agentic home energy management* (arXiv:2607.04569). arXiv. https://doi.org/10.48550/arXiv.2607.04569
- **Method:** a ReAct agent with five backends, evaluated against MILP over 12 tariff days and a 7-day rolling run.
- **Key findings:** 96.7-98.0% of the available savings; failures include fabricated schedules. The authors call for a deterministic validator.
- **Relevance:** SQ1. Already cited in the thesis. Its recommendation supports the thesis's deterministic guard.
- **Potential use:** Sections 2.4 and 2.5; Chapter 6.

**S09.** El Makroum, R., Zwickl-Bernhard, S., Kranzl, L., & Auer, H. (2026). Conversational demand response: Bidirectional aggregator-prosumer coordination through agentic AI. In *2026 22nd International Conference on the European Energy Market (EEM)* (pp. 1-6). IEEE. https://doi.org/10.1109/EEM68581.2026.11589778
- **Method:** a two-tier agent architecture in which the HEMS agent calls a MILP battery optimiser, evaluated as a proof of concept.
- **Key findings:** interactions complete in under 12 s.
- **Relevance:** SQ1. A language model that calls an optimiser as a tool, as the thesis's harness does with EMHASS.
- **Potential use:** Section 2.4.

**S10.** Lim, E. J., Li, Z., & Stein, S. (2026). AdaHome: An adaptive smart home assistant using local small language models. In *Proceedings of the 28th International Conference on Multimodal Interaction* (pp. 472-476). ACM. https://doi.org/10.1145/3776574.3831158
- **Method:** intent routing with a local 3B model, evaluated on 90 commands.
- **Key findings:** 86.7% on direct commands, up to 3x lower latency, 88% preference consistency.
- **Relevance:** SQ3.
- **Potential use:** Section 2.4.

**S11.** Jung, W. (2026). *A comprehensive evaluation framework for conversational home energy management systems* (arXiv:2610.00073). arXiv. https://doi.org/10.48550/arXiv.2610.00073
- **Method:** a 23-metric framework with an LLM-as-judge validated against human coders, applied to 970 dialogues.
- **Key findings:** the framework separates four HEMS configurations.
- **Relevance:** SQ1 evaluation design.
- **Potential use:** Section 3 (evaluation design); limitations of simulated users.

**S12.** Birkmose, R., Reece, N. M., Norvin, E. H., Bjerva, J., & Zhang, M. (2025). *On-device LLMs for Home Assistant: Dual role in intent detection and response generation* (arXiv:2502.12923). arXiv. https://doi.org/10.48550/arXiv.2502.12923
- **Method:** fine-tuned 0.5B and 1.5B models on CPU-only hardware, at several quantisation levels.
- **Key findings:** 80-86% accuracy on noisy and out-of-domain prompts; 5-6 s per query; 4-bit quantisation loses accuracy.
- **Relevance:** SQ3. CPU-only latency, comparable with the thesis's CPU measurements.
- **Potential use:** Section 2.4; discussion of SQ3.

**S13.** Michelon, F., Zhou, Y., & Morstyn, T. (2025). Large language model interface for home energy management systems. In *Proceedings of the 16th ACM International Conference on Future and Sustainable Energy Systems (e-Energy '25)* (pp. 590-602). ACM. https://doi.org/10.1145/3679240.3734586
- **Method:** Mistral-7B agents parameterise a HEMS through dialogue, evaluated with LLM-simulated users.
- **Key findings:** 88% average parameter retrieval accuracy.
- **Relevance:** SQ1, the nearest prior work. Already cited in the thesis.
- **Potential use:** Sections 2.4 and 2.5; Chapter 6.

**S14.** Giudici, M., Sironi, A., Villa, I., Scherini, S., & Garzotto, F. (2025). *Generating HomeAssistant automations using an LLM-based chatbot* (arXiv:2505.02802). arXiv. https://doi.org/10.48550/arXiv.2505.02802
- **Method:** GPT and Llama models generate Home Assistant routines; 40 commands; user study with N = 56.
- **Key findings:** mostly valid JSON, with syntax errors; users found it engaging.
- **Relevance:** SQ1, in the Home Assistant ecosystem.
- **Potential use:** Section 2.2 or 2.4.

**S15.** Choi, Y., Jung, D., & Kim, H. (2025). DESAMO: A device for elder-friendly smart homes powered by embedded LLM with audio modality. In *Adjunct Proceedings of the 38th Annual ACM Symposium on User Interface Software and Technology* (pp. 1-3). ACM. https://doi.org/10.1145/3746058.3758344
- **Method:** a 3B audio LLM on a Jetson board, piloted on 300 samples.
- **Key findings:** 98% intent accuracy (screening note).
- **Relevance:** SQ3, an edge board. A 3-page paper, so the evidence is thin.
- **Potential use:** Section 2.4.

**S16.** He, T., & Jazizadeh, F. (2025). *Context-aware LLM-based AI agents for human-centered energy management systems in smart buildings* (arXiv:2512.25055). arXiv. https://doi.org/10.48550/arXiv.2512.25055
- **Method:** a GPT-4o agent evaluated on 480 queries over four residential datasets.
- **Key findings:** accuracy ranges from 86% for device control down to 49% for cost estimation.
- **Relevance:** SQ1. Numeric tasks are the weak point, which supports leaving arithmetic to the optimiser.
- **Potential use:** Section 2.4; design rationale.

**S17.** Gupta, R., & Haider, S. (2025). BitRL-Light: 1-bit LLM agents with deep reinforcement learning for energy-efficient smart home lighting optimization. In *2025 IEEE International Performance, Computing, and Communications Conference (IPCCC)* (pp. 1-2). IEEE. https://doi.org/10.1109/IPCCC66453.2025.11304691
- **Method:** a 1-bit 1B model with DQN on a Raspberry Pi 4, in a two-household simulation.
- **Key findings:** 32% energy saving vs rules; under 200 ms latency.
- **Relevance:** SQ3. The only included study that reports the model's own energy use on a Raspberry Pi. A 2-page paper.
- **Potential use:** Section 2.4; discussion of SQ3.

**S18.** El Makroum, R., Zwickl-Bernhard, S., & Kranzl, L. (2026). Agentic AI home energy management system: A large language model framework for residential load scheduling. *Results in Engineering, 29*, 109857. https://doi.org/10.1016/j.rineng.2026.109857
- **Method:** a hierarchical ReAct agent system using open-source models, evaluated against a MILP optimum over 75 runs.
- **Key findings:** only Llama-3.3-70B matches the MILP cost for all appliances.
- **Relevance:** SQ1. Already cited in the thesis.
- **Potential use:** Sections 2.4 and 2.5; Chapter 6.

**S19.** King, E., Yu, H., Lee, S., & Julien, C. (2024). Sasha: Creative goal-oriented reasoning in smart homes with large language models. *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies, 8*(1), 1-38. https://doi.org/10.1145/3643505
- **Method:** a survey and a hands-on user study of LLM-made action plans.
- **Key findings:** LLMs reason creatively about under-specified goals but show recurring failure patterns.
- **Relevance:** SQ1, the interpretation of loosely stated plans.
- **Potential use:** Section 2.4.

**S20.** Wu, X., Wu, Z., Zhang, J., Fan, X., Ding, Z., Zhuang, Y., Yuan, M., Du, Y., Jia, H., Mu, Y., & Chen, J. (2026). *EnergyBridge: Benchmarking household energy management, user participation, and grid flexibility* (arXiv:2608.08691). arXiv. https://doi.org/10.48550/arXiv.2608.08691
- **Method:** a benchmark with EnergyPlus models of two cities and an LLM user simulator validated on 584 human judgements.
- **Key findings:** highest simulated authorisation and lowest event energy among the systems compared.
- **Relevance:** SQ1 and SQ2. An agent working with MPC and MILP plans, and residents authorising them.
- **Potential use:** Sections 2.4 and 2.5.

**S21.** Shioda, T., Terashima, K., & Nagai, T. (2026). *Verifier-based reinforcement fine-tuning of reasoning models for thermal energy storage control* (arXiv:2607.12856). arXiv. https://doi.org/10.48550/arXiv.2607.12856
- **Method:** reinforcement fine-tuning of an open-weight 20B model with rewards from dynamic programming.
- **Key findings:** emissions fall to near the DP optimum after 30 training prompts; GPT-4o is worse than no storage.
- **Relevance:** SQ2 and SQ3, but in an office building.
- **Potential use:** Section 2.4.

**S22.** Bhatt, K., Lin, X., Amos, M., Salim, F. D., & Hu, W. (2026). *ThermoLLM: LLM-based multi-zone HVAC control with a spatiotemporal context* (arXiv:2606.22911). arXiv. https://doi.org/10.48550/arXiv.2606.22911
- **Method:** an LLM sets zone setpoints from a knowledge graph and recent history, in six scenarios.
- **Key findings:** the best energy-comfort trade-off in all six scenarios.
- **Relevance:** SQ2, but in an office building.
- **Potential use:** Section 2.4.

**S23.** Zhong, D., Xing, T., Sun, K., Yang, X., Huang, H., Qaisar, I., Jia, T., Wang, S., & Zhao, Q. (2026). *Hierarchical control framework integrating LLMs with RL for decarbonized HVAC operation* (arXiv:2603.26050). arXiv. https://doi.org/10.48550/arXiv.2603.26050
- **Method:** a fine-tuned 8B model masks actions for an RL agent, in a calibrated simulator.
- **Key findings:** PPD 7.30%, lower energy use than every RL baseline.
- **Relevance:** SQ2 and SQ3, but in an office building.
- **Potential use:** Section 2.4.

**S24.** Purnananda, V., Wruck, B. J., & Guo, M. (2026). *Evolving LLM-derived control policies for residential EV charging and vehicle-to-grid energy optimization* (arXiv:2602.07275). arXiv. https://doi.org/10.48550/arXiv.2602.07275
- **Method:** LLM-driven program search in EV2Gym.
- **Key findings:** readable policies reach 118% of the baseline profit.
- **Relevance:** SQ2, a residential EV.
- **Potential use:** Section 2.4.

**S25.** Sanguinetti, M., Perniciano, A., Zedda, L., Loddo, A., Di Ruberto, C., & Atzori, M. (2025). *From user preferences to optimization constraints using large language models* (arXiv:2503.21360). arXiv. https://doi.org/10.48550/arXiv.2503.21360
- **Method:** zero-, one- and few-shot translation of Italian utterances into constraints, on a pilot dataset.
- **Key findings:** establishes a baseline; dataset and code are released.
- **Relevance:** SQ1, the task closest to the thesis's plan reading. Already cited in the thesis.
- **Potential use:** Sections 2.4 and 2.5.

**S26.** Sommer, A., Bazan, P., Babaeian, B., Fellerer, J., Powell, W. B., & German, R. (2025). *Adaptive self-improvement for smarter energy systems using agentic policy search* (arXiv:2501.19340). arXiv. https://doi.org/10.48550/arXiv.2501.19340
- **Method:** LLM agents propose and refine battery control code over seven simulated days.
- **Key findings:** 6.20 EUR profit vs -10.70 EUR without a battery, close to the LP optimum.
- **Relevance:** SQ2, in the same residential PV-battery setting as the thesis.
- **Potential use:** Section 2.4; Chapter 6.

**S27.** Mongaillard, T., Lasaulce, S., Hicheur, O., Zhang, C., Bariah, L., Varma, V. S., Zou, H., Zhao, Q., & Debbah, M. (2024). *Large language models for power scheduling: A user-centric approach* (arXiv:2407.00476). arXiv. https://doi.org/10.48550/arXiv.2407.00476
- **Method:** three Llama 3 8B agents (local, via Ollama) turn EV-charging voice requests into optimisation problems.
- **Key findings:** more candidate problems can lower accuracy.
- **Relevance:** SQ1 and SQ3, the nearest prior work for a local model feeding an optimiser.
- **Potential use:** Sections 2.4 and 2.5; Chapter 6.

## Recommended use in the thesis

| Section | Studies |
|---|---|
| 2.4 SLMs in home energy management (charting tables by SQ, as Section 3.2 says) | All 27; Table A and Table B shortened to one table per sub-question |
| 2.5 Research gap | S13, S27 (nearest prior work); S08, S18 (MILP comparisons); S04, S01 (local-first with fallback); S17 (energy on a Raspberry Pi) |
| 3 Evaluation design | S11, S20 (validated simulated users), S08 (rolling deployment against MILP) |
| 6 Discussion | S08, S13, S18, S26 (results to compare with), S16 (numeric tasks are weak), S03 (constrained outputs) |

**Note for the author:** since 23 December 2026, Tables 2.7 to 2.9 of the thesis chart and cite all 27 studies (5 were cited before).
