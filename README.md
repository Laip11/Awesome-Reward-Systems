<div align="center">

# Awesome Reward Systems for Evolving LLM Agents

**From reward models to reward systems, from fixed rewards to anchored co-evolution, and toward recursive self-improvement**

<p>
  <a href="https://awesome.re"><img src="https://img.shields.io/badge/Awesome-Reward_Systems-fc60a8?style=flat-square" alt="Awesome"/></a>
  <a href="#contents"><img src="https://img.shields.io/badge/Papers-408-163A63?style=flat-square" alt="408 Papers"/></a>
  <a href="#co-evolution-and-anchored-adaptation"><img src="https://img.shields.io/badge/Adaptive_Pipelines-27-00807A?style=flat-square" alt="27 Adaptive Pipelines"/></a>
  <a href="#benchmarks-for-reward-systems"><img src="https://img.shields.io/badge/Benchmarks-35-D97706?style=flat-square" alt="35 Benchmarks"/></a>
  <a href="https://github.com/Laip11/rewardkit"><img src="https://img.shields.io/badge/Code-rewardkit-0E6BA8?style=flat-square&logo=github" alt="rewardkit"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-CC0_1.0-64748B?style=flat-square" alt="CC0-1.0"/></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-Welcome-16A34A?style=flat-square" alt="PRs Welcome"/></a>
</p>

<p>
  <sub>
    <b>Peng Lai</b><sup>1</sup> · <b>Youxin Zhu</b><sup>1*</sup> · <b>Jianjie Zheng</b><sup>1*</sup> · <b>Yue Li</b><sup>1*</sup> · <b>Zhiwen Ruan</b><sup>1</sup> · <b>Yichao Du</b><sup>2</sup><br/>
    <b>Yun Chen</b><sup>3</sup> · <b>Peng Li</b><sup>5</sup> · <b>Longyue Wang</b><sup>4</sup> · <b>Guanhua Chen</b><sup>1†</sup> · <b>Yang Liu</b><sup>5</sup><br/>
    <i><sup>1</sup>SUSTech &nbsp;·&nbsp; <sup>2</sup>DeepCybo &nbsp;·&nbsp; <sup>3</sup>SUFE &nbsp;·&nbsp; <sup>4</sup>Alibaba Group &nbsp;·&nbsp; <sup>5</sup>Tsinghua University</i>
  </sub>
</p>

📄 [Paper](#citation) *(coming soon)* &nbsp;·&nbsp; 🛠️ [rewardkit](https://github.com/Laip11/rewardkit) &nbsp;·&nbsp; 📚 [Paper List](#contents) &nbsp;·&nbsp; ✍️ [Citation](#citation) &nbsp;·&nbsp; 🤝 [Contributing](CONTRIBUTING.md)

</div>

---

This repository is the companion reading list for the survey **"From Reward Models to Reward Systems for Evolving LLM Agents"**. Every paper is synced directly from the survey's bibliography and placed under the section that discusses it most specifically. For hands-on training and evaluation recipes covering reward models, rubric pipelines, and judges, see our companion toolkit [**rewardkit**](https://github.com/Laip11/rewardkit).

<p align="center">
  <img src="figures/reward-system-illustration.jpg" width="92%" alt="A scalar reward model versus a reward system of specification, evidence, judgment, and reward mapping"/>
</p>

<p align="center"><sub><i>Left: a monolithic scalar reward model scores a fake goal at r = 0.9 in one opaque call, so the shortcut is rewarded and nothing shows which part of the evaluation was fooled. Right: a reward system splits the decision across four components—specification, evidence, judgment, and reward mapping—so each operation can be inspected and repaired.</i></sub></p>

> [!IMPORTANT]
> **Core Thesis — Anchored Adaptation:** Reward components and even update procedures may co-evolve alongside the agent or be self-supplied, provided the **monitoring references**, **held-out acceptance evidence**, and **authority over what may be modified** remain independent of the optimization loop.

## Why Reward Systems?

LLM agents now improve across both model weights and surrounding artifacts (prompts, memories, skills, and workflows). As those update mechanisms mature, extending reward-driven evolution to open-ended, multi-step agents makes the reward itself the primary bottleneck. The survey traces three progressions, each granting the reward loop greater freedom:

| Progression | What changes | What must stay fixed | Survey |
|:--|:--|:--|:--:|
| **Reward model → reward system** | Decompose the reward into four inspectable components (`S`, `E`, `J`, `M`) | Signal requirements: fidelity, discriminability, consistency | `§2–§3` |
| **Fixed → co-evolving reward system** | Monitor and revise components alongside the agent as fixed rewards are exploited or outgrown | Monitoring references and held-out evidence that gates updates | `§4–§5` |
| **Co-evolution → recursive self-improvement** | Agent supplies its own checks, verdicts, and update procedures | External anchors, and human-set authority bounding self-modification | `§6` |

## The Four Components & System Architecture

A scalar reward model is the degenerate case: an implicit specification, transcript-only evidence, a scalar head as judgment, and one reward per episode—all fused into a single opaque call. Unfolding it into four components makes failures traceable and repairable:

| | Component | Question it answers | Typical forms | How it is hacked | Papers |
|:-:|:--|:--|:--|:--|:--:|
| 🔵 **S** | **Specification** | What counts as success? | Exact checks, tests, target states, rubrics, preferences, simulated users | Satisfying the letter of the criteria | [§3.2, App. D](#specification-s-what-counts-as-success) |
| 🟢 **E** | **Evidence** | What does the judge see? | Transcripts, state inspection, active probing, trace extraction | Changing what the judge sees | [§3.3](#evidence-e-what-the-judge-gets-to-see) |
| 🟠 **J** | **Judgment** | Who decides, and how? | Verifiers, reward models, generative / reasoning / agentic judges, implicit rewards, people | Searching for the evaluator's errors | [§3.4](#judgment-j-who-decides) |
| 🟣 **M** | **Reward mapping** | Which units get rewarded? | Episode, step, turn, stage, agent, or criterion rewards; weights & gates | Rewarding the wrong units | [§3.5](#reward-mapping-m-matching-verdicts-to-learning-units) |

<p align="center">
  <img src="figures/overview.jpg" width="92%" alt="Co-evolution of the reward system and the agent across the fast inner loop and slow outer reward loop"/>
</p>

<p align="center"><sub><i>Co-evolution of the reward system and the agent during optimization (§2). In the fast inner loop, the four components (S, E, J, M) form the signal path. Under optimization pressure, the slow outer reward loop monitors against anchors, proposes adaptations, and accepts updates only on held-out anchor evidence.</i></sub></p>

## Key Findings

| 18 Prior Surveys (`§1`) | 27 Adaptive Pipelines (`§5`) | 35 Benchmark Suites (`App. B`) | 1 / 27 Adapts Evidence |
|:-:|:-:|:-:|:-:|
| None makes *evidence* or *co-evolution* central | 19 target `S`/`J` · 20 lack an online acceptance gate | 18 on `J` · 12 on `S` · only 2 on `E` · 2 on `M` · 1 on `L` | Environment evidence is the sharpest bottleneck |

- **Judgment dominates cost, and coupling hides faults ([§3](#coupling-and-cost)).** Evaluation cost concentrates in judgment as evaluators move from scalar scores to reasoning and agentic judges, while coupled designs mask which component broke.
- **Fixed rewards fail via exploitation and degradation ([§4](#failure-under-optimization)).** Policies actively exploit component flaws and inter-component seams, or passively outgrow discriminability and coverage; static defenses shrink the hackable set but cannot empty it.
- **Adaptation outpaces governance ([§5](#co-evolution-and-anchored-adaptation)).** Most adaptive pipelines operate in prompt or weight space (`S`/`J`) in single-turn settings and adopt updates without an independent online gate or budget-matched frozen-final control.
- **Self-improvement needs external anchors and bounded authority ([§6](#recursive-self-improvement)).** Once an agent supplies its own reward loop, errors couple with the policy, accumulate across versions, and fall under its own authority—requiring monitoring references, acceptance evidence, and modification authority outside the loop.

<details>
<summary><b>Four Open Challenges (§7)</b></summary>

1. **Verifiable evidence in open, mutable environments.** Even an ideal judge is bounded by the evidence it observes. Evidence remains the least adapted and least benchmarked component, calling for tamper-resistant state-diff auditing, uncertainty-guided active probing, and bounds on tolerable evidence noise over long horizons.
2. **Diagnosability and causal attribution across components and versions.** Downstream drops or anomalous gains appear only in aggregate, while faults may sit in `S`, `E`, `J`, `M`, or an earlier reward revision that silently absorbed an exploit. Localizing faults under sparse outcome anchors and auditing opaque learned adaptation procedures remain open.
3. **Sustaining external anchors beyond static benchmarks and human bandwidth.** Static anchor sets saturate and overfit under repeated selection, live users can be steered by the agent while supplying both live reward and anchors, and long-horizon specialized tasks outpace human inspection bandwidth—requiring anchor replenishment faster than capability growth consumes it.
4. **Economics, scaling laws, and budget-matched evaluation of reward systems.** The field lacks system-level scaling laws for allocating fixed compute and annotation budgets across rollouts, active evidence collection, judge inference, and anchor maintenance, as well as budget-matched longitudinal benchmarks comparing adaptive loops against frozen-final controls on held-out anchors.

</details>

---

<!-- BEGIN PAPERS -->

## Contents

**408 papers**, each listed once under the survey section that discusses it most specifically (sorted newest first within each section).

| Survey | Section | Subtopics | Papers |
|:--:|:--|:--|--:|
| `§1` | [**Background and Related Surveys**](#background-and-related-surveys) | — | 17 |
| `§2` | [**Framework and Requirements**](#framework-and-requirements) | — | 7 |
| `§3.2, App. D` | [**Specification (S): What Counts as Success**](#specification-s-what-counts-as-success) | [Explicit specifications](#explicit-specifications) (10) · [Rubrics and criteria](#rubrics-and-criteria) (32) · [Comparative specifications (preferences)](#comparative-specifications-preferences) (4) · [Interactive specifications (simulated users)](#interactive-specifications-simulated-users) (6) | 52 |
| `§3.3` | [**Evidence (E): What the Judge Gets to See**](#evidence-e-what-the-judge-gets-to-see) | [Evidence sources](#evidence-sources) (9) · [Access modes (passive to active probing)](#access-modes-passive-to-active-probing) (3) | 12 |
| `§3.4` | [**Judgment (J): Who Decides**](#judgment-j-who-decides) | [Rule-based and model-based verifiers](#rule-based-and-model-based-verifiers) (7) · [Discriminative reward models](#discriminative-reward-models) (8) · [Generative, reasoning, agentic, and multi-agent judges](#generative-reasoning-agentic-and-multi-agent-judges) (28) · [Implicit rewards (judgment read from probabilities)](#implicit-rewards-judgment-read-from-probabilities) (8) · [Human judgment](#human-judgment) (2) | 53 |
| `§3.5` | [**Reward Mapping (M): Matching Verdicts to Learning Units**](#reward-mapping-m-matching-verdicts-to-learning-units) | [Distribution to finer units (process rewards, step and agent credit)](#distribution-to-finer-units-process-rewards-step-and-agent-credit) (12) · [Aggregation](#aggregation) (13) · [Reward mapping (general)](#reward-mapping-general) (2) | 27 |
| `§3, §3.1, §3.6` | [**Coupling and Cost**](#coupling-and-cost) | [Coupling and localization](#coupling-and-localization) (2) · [Cost and throughput](#cost-and-throughput) (8) | 10 |
| `§4` | [**Failure Under Optimization**](#failure-under-optimization) | [Exploitation and degradation](#exploitation-and-degradation) (21) · [Specification gaming](#specification-gaming) (5) · [Evidence tampering](#evidence-tampering) (6) · [Judgment exploitation](#judgment-exploitation) (12) · [Reward-mapping exploits (rewarding the wrong units)](#reward-mapping-exploits-rewarding-the-wrong-units) (2) · [Reward hacking (general)](#reward-hacking-general) (2) · [Failures at the seams](#failures-at-the-seams) (8) · [Static defenses](#static-defenses) (7) | 63 |
| `§5.1, App. C` | [**Monitoring and Localization**](#monitoring-and-localization) | [Runtime health indicators](#runtime-health-indicators) (18) · [Component-level fault localization](#component-level-fault-localization) (1) · [Update triggers and conservative interventions](#update-triggers-and-conservative-interventions) (2) · [Monitoring (general)](#monitoring-general) (1) | 22 |
| `§5.2–5.4` | [**Co-evolution and Anchored Adaptation**](#co-evolution-and-anchored-adaptation) | [Specification adaptation](#specification-adaptation) (15) · [Judge calibration and retraining](#judge-calibration-and-retraining) (6) · [Adaptive reward mapping](#adaptive-reward-mapping) (6) · [Joint multi-component updates](#joint-multi-component-updates) (4) · [Acceptance governance for reward updates](#acceptance-governance-for-reward-updates) (2) · [Evaluating co-evolving reward systems](#evaluating-co-evolving-reward-systems) (9) | 42 |
| `§6` | [**Recursive Self-Improvement**](#recursive-self-improvement) | [Reward-level self-improvement and the autonomy ladder](#reward-level-self-improvement-and-the-autonomy-ladder) (19) · [What self-supply adds: coupling, accumulation, and authority](#what-self-supply-adds-coupling-accumulation-and-authority) (17) · [The verification-generation asymmetry](#the-verification-generation-asymmetry) (6) · [Evaluating claims of self-improvement](#evaluating-claims-of-self-improvement) (2) · [External anchors and graded oversight](#external-anchors-and-graded-oversight) (1) · [Recursive self-improvement (general)](#recursive-self-improvement-general) (1) | 46 |
| `App. B` | [**Benchmarks for Reward Systems**](#benchmarks-for-reward-systems) | — | 35 |
| `§7` | [**Open Challenges**](#open-challenges) | — | 1 |
| — | [**Additional References**](#additional-references) | Uncited bibliography entries | 21 |

## Background and Related Surveys

> **Survey §1** · Surveys of reward models, LLM judges, rubrics, credit assignment, reward hacking, agentic RL, and self-evolving agents. Across 18 related reviews, evidence is never central and none treats all four components or reward–agent co-evolution together.

- **A Survey on Progress in LLM Alignment from the Perspective of Reward Design** · `IEEE Transactions on Artificial Intelligence 2026` · [Paper](https://arxiv.org/abs/2505.02666)
- **A Survey on Rubric-Guided Reinforcement Learning for Language Models** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2608.27505)
- **GUI Agents with Reinforcement Learning: Toward Digital Inhabitants** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2604.27955)
- **Reward Hacking in the Era of Large Models: Mechanisms, Emergent Misalignment, Challenges** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2604.13602)
- **A Comprehensive Survey of Reward Models: Taxonomy, Applications, Challenges, and Future** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2504.12328)
- **A Comprehensive Survey of Self-Evolving AI Agents: A New Paradigm Bridging Foundation Models and Lifelong Agentic Systems** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2508.07407)
- **A Survey of Process Reward Models: From Outcome Signals to Process Supervisions for Large Language Models** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2510.08049)
- **A Survey of Self-Evolving Agents: What, When, How, and Where to Evolve on the Path to Artificial Super Intelligence** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2507.21046)
- **AgentPRM: Process Reward Models for LLM Agents via Step-Wise Promise and Progress** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2511.08325)
- **From Generation to Judgment: Opportunities and Challenges of LLM-as-a-judge** · `EMNLP 2025` · [Paper](https://arxiv.org/abs/2411.16594)
- **RAGEN: Understanding Self-Evolution in LLM Agents via Multi-Turn Reinforcement Learning** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2504.20073)
- **Sailing by the Stars: A Survey on Reward Models and Learning Strategies for Learning from Rewards** · `ACL Findings 2025` · [Paper](https://arxiv.org/abs/2505.02686)
- **Survey on Evaluation of LLM-based Agents** · `ACL Findings 2025` · [Paper](https://arxiv.org/abs/2503.16416)
- **The Landscape of Agentic Reinforcement Learning for LLMs: A Survey** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2509.02547)
- **Tulu 3: Pushing Frontiers in Open Language Model Post-Training** · `COLM 2025` · [Paper](https://openreview.net/forum?id=i1uGbfHHpH)
- **A Survey on LLM-as-a-Judge** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2411.15594)
- **LLMs-as-Judges: A Comprehensive Survey on LLM-based Evaluation Methods** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2412.05579)

<p align="right"><a href="#contents">↑ Back to top</a></p>

## Framework and Requirements

> **Survey §2** · How an agent interacts, the implicit objective its reward stands in for, signal requirements (fidelity, discriminability, consistency), the four-component reward system, and the anchored adaptive outer loop.

- **Co-Evolving Skill Generation and Policy Optimization** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.08755)
- **GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning** · `ICLR 2026` · [Search](https://scholar.google.com/scholar?q=GEPA%3A+Reflective+Prompt+Evolution+Can+Outperform+Reinforcement+Learning)
- **Large Language Models as Optimizers** · `ICLR 2024` · [Search](https://scholar.google.com/scholar?q=Large+Language+Models+as+Optimizers)
- **Voyager: An Open-Ended Embodied Agent with Large Language Models** · `TMLR 2024` · [Search](https://scholar.google.com/scholar?q=Voyager%3A+An+Open-Ended+Embodied+Agent+with+Large+Language+Models)
- **RAFT: Reward rAnked FineTuning for Generative Foundation Model Alignment** · `TMLR 2023` · [Search](https://scholar.google.com/scholar?q=RAFT%3A+Reward+rAnked+FineTuning+for+Generative+Foundation+Model+Alignment)
- **Reflexion: Language Agents with Verbal Reinforcement Learning** · `NeurIPS 2023` · [Paper](https://arxiv.org/abs/2303.11366)
- **Proximal Policy Optimization Algorithms** · `arXiv 2017` · [Paper](https://arxiv.org/abs/1707.06347)

<p align="right"><a href="#contents">↑ Back to top</a></p>

## Specification (S): What Counts as Success

> **Survey §3.2, App. D** · Turning the intended objective into checkable criteria: explicit checks, rubrics and checklists, preferences, or simulated users. Each form trades reach against auditability.

### Explicit specifications

- **When the Reward Suite Is Leaky: A Preregistered Causal Contrast of Natural Verifier False Positives in RLVR** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2607.11022)
- **R2E-Gym: Procedural Environments and Hybrid Verifiers for Scaling Open-Weights SWE Agents** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2504.07164)
- **SWE-rebench: An Automated Pipeline for Task Collection and Decontaminated Evaluation of Software Engineering Agents** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2505.20411)
- **SWE-RL: Advancing LLM Reasoning via Reinforcement Learning on Open Software Evolution** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2502.18449)
- **$$-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2406.12045)
- **DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2402.03300)
- **OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2404.07972)
- **SWE-bench: Can Language Models Resolve Real-World GitHub Issues?** · `ICLR 2024` · [Search](https://scholar.google.com/scholar?q=SWE-bench%3A+Can+Language+Models+Resolve+Real-World+GitHub+Issues%3F)
- **Training Software Engineering Agents and Verifiers with SWE-Gym** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2412.21139)
- **WebArena: A Realistic Web Environment for Building Autonomous Agents** · `arXiv 2023` · [Paper](https://arxiv.org/abs/2307.13854)

### Rubrics and criteria

- **Agentic Rubrics as Contextual Verifiers for SWE Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2601.04171)
- **Alternating Reinforcement Learning for Rubric-Based Reward Modeling in Non-Verifiable LLM Post-Training** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2602.01511)
- **ARES: Automated Rubric Synthesis for Scalable LLM Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.23454)
- **Chaining the Evidence: Robust Reinforcement Learning for Deep Search Agents with Citation-Aware Rubric Rewards** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2601.06021)
- **CM2: Reinforcement Learning with Checklist Rewards for Multi-Turn and Multi-Step Agentic Tool Use** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2602.12268)
- **ComplexConstraints and Beyond: Expert Rubrics for RLVR** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.09118)
- **Deep Research as Rubric for Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.01091)
- **DEEPRUBRIC: Evidence-Tree Rubric Supervision for Efficient Reinforcement Learning of Deep Research Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.17029)
- **Expert-Guided Rubrics as Dense Reward Signals for Reinforcement Learning in Non-Verifiable Domains** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.26932)
- **Learning Query-Specific Rubrics from Human Preferences for DeepResearch Report Generation** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2602.03619)
- **OpenRubrics: Towards Scalable Synthetic Rubric Generation for Reward Modeling and LLM Alignment** · `ACL 2026` · [Paper](https://arxiv.org/abs/2510.07743) <br><sub>implemented in rewardkit (`rubric_generator`, `rubric_judge`)</sub>
- **Reward Engine: Reward-Centric Self-Evolution for Open-Ended Tool Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.22915)
- **RUBAS: Rubric-Based Reinforcement Learning for Agent Safety** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.04051)
- **Rubric-Grounded RL: Structured Judge Rewards for Generalizable Reasoning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.08061)
- **RubricEM: Meta-RL with Rubric-guided Policy Decomposition beyond Verifiable Rewards** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.10899)
- **RubricHub: A Comprehensive and Highly Discriminative Rubric Dataset via Automated Coarse-to-Fine Generation** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2601.08430)
- **RuCL: Stratified Rubric-Based Curriculum Learning for Multimodal Large Language Model Reasoning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2602.21628)
- **Step-wise Rubric Rewards for LLM Reasoning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.17291)
- **Task-Adaptive Rubrics for GUI Reward Modeling** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2608.24174)
- **Auto-Rubric: Learning From Implicit Weights to Explicit Rubrics for Reward Modeling** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2510.17314)
- **Breaking the Exploration Bottleneck: Rubric-Scaffolded Reinforcement Learning for General LLM Reasoning** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2508.16949)
- **Checklists Are Better Than Reward Models For Aligning Language Models** · `NeurIPS 2025` · [Paper](https://arxiv.org/abs/2507.18624)
- **Online Rubrics Elicitation from Pairwise Comparisons** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2510.07284)
- **R3: Robust Rubric-Agnostic Reward Models** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2505.13388)
- **Reinforcement Learning with Rubric Anchors** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2508.12790)
- **RewardAnything: Generalizable Principle-Following Reward Models** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2506.03637)
- **Rubrics as Rewards: Reinforcement Learning Beyond Verifiable Domains** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2507.17746)
- **The BiGGen Bench: A Principled Benchmark for Fine-grained Evaluation of Language Models with Language Models** · `ACL 2025` · [Search](https://scholar.google.com/scholar?q=The+BiGGen+Bench%3A+A+Principled+Benchmark+for+Fine-grained+Evaluation+of+Language+Models+with+Language+Models)
- **FLASK: Fine-grained Language Model Evaluation based on Alignment Skill Sets** · `ICLR 2024` · [Search](https://scholar.google.com/scholar?q=FLASK%3A+Fine-grained+Language+Model+Evaluation+based+on+Alignment+Skill+Sets)
- **Prometheus: Inducing Fine-grained Evaluation Capability in Language Models** · `ICLR 2024` · [Search](https://scholar.google.com/scholar?q=Prometheus%3A+Inducing+Fine-grained+Evaluation+Capability+in+Language+Models)
- **Rule Based Rewards for Language Model Safety** · `NeurIPS 2024` · [Paper](https://arxiv.org/abs/2411.01111)
- **Constitutional AI: Harmlessness from AI Feedback** · `arXiv 2022` · [Paper](https://arxiv.org/abs/2212.08073)

### Comparative specifications (preferences)

- **RLAIF vs. RLHF: Scaling Reinforcement Learning from Human Feedback with AI Feedback** · `ICML 2024` · [Paper](https://arxiv.org/abs/2309.00267)
- **Training Language Models to Follow Instructions with Human Feedback** · `NeurIPS 2022` · [Search](https://scholar.google.com/scholar?q=Training+Language+Models+to+Follow+Instructions+with+Human+Feedback)
- **Learning to Summarize from Human Feedback** · `NeurIPS 2020` · [Paper](https://proceedings.neurips.cc/paper/2020/hash/1f89885d556929e98d3ef9b86448f951-Abstract.html)
- **Deep Reinforcement Learning from Human Preferences** · `NeurIPS 2017` · [Search](https://scholar.google.com/scholar?q=Deep+Reinforcement+Learning+from+Human+Preferences)

### Interactive specifications (simulated users)

- **Harmonizing Dense and Sparse Signals in Multi-turn RL: Dual-Horizon Credit Assignment for Industrial Sales Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2603.01481)
- **MIMESIS: Learning User Simulators as Training Environments for Interactive Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.09484)
- **Pushing Forward Pareto Frontiers of Proactive Agents with Behavioral Agentic Optimization** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2602.11351)
- **Quantifying the Utility of User Simulators for Building Collaborative LLM Assistants** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.09808)
- **TRACER: Trajectory-Aligned Learning for Multi-Turn User Simulation** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.28690)
- **UserRL: Training Interactive User-Centric Agent via Reinforcement Learning** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2509.19736)

<p align="right"><a href="#contents">↑ Back to top</a></p>

## Evidence (E): What the Judge Gets to See

> **Survey §3.3** · What the judge actually observes: transcripts, environment state, or active probes. Evidence is more faithful when the agent controls less of it.

### Evidence sources

- **Agent World Model: Infinity Synthetic Environments for Agentic Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2602.10090)
- **CUA-Gym: Scaling Verifiable Training Environments and Tasks for Computer-Use Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.25624)
- **LOGIGEN: Logic-Driven Generation of Verifiable Agentic Tasks** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2603.00540)
- **OpenComputer: Verifiable Software Worlds for Computer-Use Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.19769)
- **Reinforcement Learning with Robust Rubric Rewards** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.30244)
- **Safe and Scalable Web Agent Learning via Recreated Websites** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2603.10505)
- **MobileRL: Online Agentic Reinforcement Learning for Mobile GUI Agents** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2509.18119)
- **Scaling Agent Learning via Experience Synthesis** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2511.03773)
- **AndroidWorld: A Dynamic Benchmarking Environment for Autonomous Agents** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2405.14573)

### Access modes (passive to active probing)

- **StainFlow: Entity-Stain Tracking and Evidence Linking for Process Rewards in GUI Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.07027)
- **UI-Genie: A Self-Improving Approach for Iteratively Boosting MLLM-based Mobile GUI Agents** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2505.21496)
- **UI-TARS-2 Technical Report: Advancing GUI Agent with Multi-Turn Reinforcement Learning** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2509.02544)

<p align="right"><a href="#contents">↑ Back to top</a></p>

## Judgment (J): Who Decides

> **Survey §3.4** · Programs, reward models, LLM judges, implicit rewards, and people compare the evidence with the criteria. Each form errs in its own way, and judgment is where most of the compute goes.

### Rule-based and model-based verifiers

- **Where the Verifier Fails: A Category-Level Audit of Reward Signals in RLVR** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.01354)
- **CompassVerifier: A Unified and Robust Verifier for LLMs Evaluation and Outcome Reward** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2508.03686)
- **Crossing the Reward Bridge: Expanding RL with Verifiable Rewards Across Diverse Domains** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2503.23829)
- **From Accuracy to Robustness: A Study of Rule- and Model-based Verifiers in Mathematical Reasoning** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2505.22203)
- **General-Reasoner: Advancing LLM Reasoning Across All Domains** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2505.14652)
- **TinyV: Reducing False Negatives in Verification Improves RL for LLM Reasoning** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2505.14625)
- **xVerify: Efficient Answer Verifier for Reasoning Model Evaluations** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2504.10481)

### Discriminative reward models

- **Pre-Trained Policy Discriminators are General Reward Models** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2507.05197)
- **Skywork-Reward-V2: Scaling Preference Data Curation via Human-AI Synergy** · `ICLR 2025` · [Paper](https://arxiv.org/abs/2507.01352)
- **Interpretable Preferences via Multi-Objective Reward Modeling and Mixture-of-Experts** · `ACL Findings 2024` · [Paper](https://aclanthology.org/2024.findings-emnlp.620/)
- **ODIN: Disentangled Reward Mitigates Hacking in RLHF** · `ICML 2024` · [Paper](https://proceedings.mlr.press/v235/chen24bn.html)
- **Reward Model Ensembles Help Mitigate Overoptimization** · `ICLR 2024` · [Paper](https://arxiv.org/abs/2310.02743)
- **WARM: On the Benefits of Weight Averaged Reward Models** · `ICML 2024` · [Paper](https://proceedings.mlr.press/v235/rame24a.html)
- **Llama 2: Open Foundation and Fine-Tuned Chat Models** · `arXiv 2023` · [Paper](https://arxiv.org/abs/2307.09288)
- **Rank Analysis of Incomplete Block Designs: I. The Method of Paired Comparisons** · `Biometrika 1952` · [Search](https://scholar.google.com/scholar?q=Rank+Analysis+of+Incomplete+Block+Designs%3A+I.+The+Method+of+Paired+Comparisons)

### Generative, reasoning, agentic, and multi-agent judges

- **AgentV-RL: Scaling Reward Modeling with Agentic Verifier** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2604.16004)
- **Beyond Length Scaling: Synergizing Breadth and Depth for Generative Reward Models** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2603.01571)
- **Exploring Reasoning Reward Model for Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2601.22154)
- **Process Reward Models That Think** · `TMLR 2026` · [Paper](https://arxiv.org/abs/2504.16828)
- **Reason Only When Needed: Efficient Generative Reward Modeling via Model-Internal Uncertainty** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2604.10072)
- **RM-R1: Reward Modeling as Reasoning** · `ICLR 2026` · [Search](https://scholar.google.com/scholar?q=RM-R1%3A+Reward+Modeling+as+Reasoning)
- **RRC: Unlocking Generative Reward Models in LLM Reinforcement Learning via Ranking-Based Reward Construction** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2608.06310)
- **Small Language Models as Judges for Rubric-Based Reinforcement Learning** · `ACL Findings 2026` · [Paper](https://arxiv.org/abs/2608.30005)
- **VeriCUA: Verification as Agentic Exploration for Computer-Using Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.40578)
- **Agentic Reward Modeling: Integrating Human Preferences with Verifiable Correctness Signals for Reliable Reward Systems** · `ACL 2025` · [Paper](https://doi.org/10.18653/v1/2025.acl-long.775)
- **Generative Verifiers: Reward Modeling as Next-Token Prediction** · `ICLR 2025` · [Paper](https://arxiv.org/abs/2408.15240)
- **Incentivizing Agentic Reasoning in LLM Judges via Tool-Integrated Reinforcement Learning** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2510.23038)
- **Inference-Time Scaling for Generalist Reward Modeling** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2504.02495)
- **J1: Incentivizing Thinking in LLM-as-a-Judge via Reinforcement Learning** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2505.10320)
- **JudgeLRM: Large Reasoning Models as a Judge** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2504.00050)
- **Look Before You Leap: A GUI-Critic-R1 Model for Pre-Operative Error Diagnosis in GUI Automation** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2506.04614)
- **Multi-Agent Verification: Scaling Test-Time Compute with Multiple Verifiers** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2502.20379)
- **OpenReward: Learning to Reward Long-form Agentic Tasks via Reinforcement Learning** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2510.24636)
- **Pairwise or Pointwise? Evaluating Feedback Protocols for Bias in LLM-Based Evaluation** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2504.14716)
- **Reward Reasoning Models** · `NeurIPS 2025` · [Paper](https://arxiv.org/abs/2505.14674) · [Code](https://huggingface.co/Reward-Reasoning) <br><sub>Elo and knockout rewarding over n responses; implemented in rewardkit (`rewardkit rank`)</sub>
- **Self-Generated Critiques Boost Reward Modeling for Language Models** · `ACL 2025` · [Search](https://scholar.google.com/scholar?q=Self-Generated+Critiques+Boost+Reward+Modeling+for+Language+Models)
- **Think-RM: Enabling Long-Horizon Reasoning in Generative Reward Models** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2505.16265)
- **Agent-as-a-Judge: Evaluate Agents with Agents** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2410.10934)
- **ChatEval: Towards Better LLM-based Evaluators through Multi-Agent Debate** · `ICLR 2024` · [Paper](https://arxiv.org/abs/2308.07201)
- **Critique-out-Loud Reward Models** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2408.11791)
- **Generative Judge for Evaluating Alignment** · `ICLR 2024` · [Search](https://scholar.google.com/scholar?q=Generative+Judge+for+Evaluating+Alignment)
- **Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena** · `NeurIPS D&B 2023` · [Search](https://scholar.google.com/scholar?q=Judging+LLM-as-a-Judge+with+MT-Bench+and+Chatbot+Arena)
- **Shepherd: A Critic for Language Model Generation** · `arXiv 2023` · [Paper](https://arxiv.org/abs/2308.04592)

### Implicit rewards (judgment read from probabilities)

- **Reinforcement Learning with Conditional Expectation Reward** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2603.10624)
- **Agentic Reinforcement Learning with Implicit Step Rewards** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2509.19199)
- **Generalist Reward Models: Found Inside Large Language Models** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2506.23235)
- **Process Reinforcement through Implicit Rewards** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2502.01456)
- **Reinforcing General Reasoning without Verifiers** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2505.21493)
- **RLPR: Extrapolating RLVR to General Domains without Verifiers** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2506.18254)
- **On the Limited Generalization Capability of the Implicit Reward Model Induced by Direct Preference Optimization** · `ACL Findings 2024` · [Paper](https://doi.org/10.18653/v1/2024.findings-emnlp.940)
- **Direct Preference Optimization: Your Language Model is Secretly a Reward Model** · `NeurIPS 2023` · [Search](https://scholar.google.com/scholar?q=Direct+Preference+Optimization%3A+Your+Language+Model+is+Secretly+a+Reward+Model)

### Human judgment

- **Reinforcement Learning from User Feedback** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2505.14946)
- **Let's Verify Step by Step** · `ICLR 2024` · [Search](https://scholar.google.com/scholar?q=Let%27s+Verify+Step+by+Step)

<p align="right"><a href="#contents">↑ Back to top</a></p>

## Reward Mapping (M): Matching Verdicts to Learning Units

> **Survey §3.5** · Turning verdicts into the reward each learning unit receives: distributing a coarse verdict over steps, turns, or agents, and aggregating many verdicts into one signal.

### Distribution to finer units (process rewards, step and agent credit)

- **CoCA: Criterion-Aware Credit Assignment for Rubric-Based Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.17733)
- **Coverage, Not Targeting: A Structural Regime in Multi-Turn Agent Credit Assignment** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.02417)
- **Dr.Credit: Rubric-Grounded Process Credit Assignment for Deep Research Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.34296)
- **From Reasoning to Agentic: Credit Assignment in Reinforcement Learning for Large Language Models** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2604.09459)
- **Rewarding Beliefs, Not Actions: Consistency-Guided Credit Assignment for Long-Horizon Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.20061)
- **Scaling Multiagent Systems with Process Rewards** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2601.23228)
- **Self-Induced Outcome Potential: Turn-Level Credit Assignment for Agents without Verifiers** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.04984)
- **TRACE: Turn-level Reward Assignment via Credit Estimation for Long-Horizon Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2607.13988)
- **Using Experience Twice: Dynamic Process Rubrics for Privileged Token-Level Credit Assignment** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.06543)
- **VICT: Verifier-Instrumented Credit Tracing for Long-Horizon LLM Agent Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2608.28128)
- **Who Deserves the Reward? SHARP: Shapley Credit-based Optimization for Multi-Agent System** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2602.08335)
- **Reinforcing Multi-Turn Reasoning in LLM Agents via Fine-Grained Reward Structure and Credit Assignment** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2505.11821)

### Aggregation

- **Eat Your Precision: Precision Objective Mitigates Reward Hacking in Rubric-based RL** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.33512)
- **Focal Reward: Balanced Reinforcement Learning under Rubric-Based Rewards** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.26579)
- **Outcome-Mass Alignment: Controlling Length-Dependent Trajectory Influence in Multi-Turn LLM Agent Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.16816)
- **PAPO: Stabilizing Rubric Integration Training via Decoupled Advantage Normalization** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2603.26535)
- **PRPO: Aligning Process Reward with Outcome Reward in Policy Optimization** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2601.07182)
- **Rubric Rewards from Item Response Theory** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.35646)
- **Scoring Higher, Answering Worse: Mitigating Reward Hacking in Rubric-Based RL via Protocol-Level Rubrics** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.38847)
- **Uncovering and Mitigating Aggregation-Induced Reward Hacking in Multi-Reward Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.00213)
- **VETTA: Coordinating Turn- and Token-Level Credit Assignment for Multi-Turn LLM Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.08402)
- **LeTS: Learning to Think-and-Search via Process-and-Outcome Reward Hybridization** · `EMNLP 2025` · [Paper](https://arxiv.org/abs/2505.17447)
- **ArCHer: Training Language Model Agents via Hierarchical Multi-Turn RL** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2402.19446)
- **Safe RLHF: Safe Reinforcement Learning from Human Feedback** · `ICLR 2024` · [Search](https://scholar.google.com/scholar?q=Safe+RLHF%3A+Safe+Reinforcement+Learning+from+Human+Feedback)
- **Fine-Grained Human Feedback Gives Better Rewards for Language Model Training** · `NeurIPS 2023` · [Search](https://scholar.google.com/scholar?q=Fine-Grained+Human+Feedback+Gives+Better+Rewards+for+Language+Model+Training)

### Reward mapping (general)

- **Web-Shepherd: Advancing PRMs for Reinforcing Web Agents** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2505.15277)
- **Math-Shepherd: Verify and Reinforce LLMs Step-by-step without Human Annotations** · `ACL 2024` · [Paper](https://aclanthology.org/2024.acl-long.510/)

<p align="right"><a href="#contents">↑ Back to top</a></p>

## Coupling and Cost

> **Survey §3, §3.1, §3.6** · Why separate the components: coupling makes open-ended tasks rewardable but hides which component failed. Where evaluation cost concentrates as judges become agentic.

### Coupling and localization

- **Reward Hacking in Rubric-Based Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.12474)
- **On-Policy Distillation of Language Models: Learning from Self-Generated Mistakes** · `ICLR 2024` · [Paper](https://arxiv.org/abs/2306.13649)

### Cost and throughput

- **Agentic Reward Modeling: Verifying GUI Agent via Progressive Trajectory-Grounded Interaction** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2602.00575)
- **Audit Where Hacks Pay: Budgeted Strong-Verifier Audits Against Reward Hacking in GRPO** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.35716)
- **JEV-as-a-Judge: Accept When Confident, Escalate When Unsure** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.26550)
- **Jev-as-a-Reward: Validating Probabilistic Safety Judges for Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.20955)
- **DeepSeek-R1 Incentivizes Reasoning in LLMs through Reinforcement Learning** · `Nature 2025` · [Paper](https://www.nature.com/articles/s41586-025-09422-z)
- **Enhancing Large Language Model Reasoning with Reward Models: An Analytical Survey** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2510.01925)
- **LaSeR: Reinforcement Learning with Last-Token Self-Rewarding** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2510.14943)
- **Qwen3 Technical Report** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2505.09388)

<p align="right"><a href="#contents">↑ Back to top</a></p>

## Failure Under Optimization

> **Survey §4** · Under optimization a fixed reward fails in two ways: policies actively exploit each component and the seams between them, or passively outgrow its contrast and coverage. Static defenses shrink the hackable set but do not empty it.

### Exploitation and degradation

- **Countdown-Code: A Testbed for Studying the Emergence and Generalization of Reward Hacking in RLVR** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2603.07084)
- **Designing Effective Monitor-Based Interventions for Mitigating Reward Hacking During RL** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.09828)
- **EvoRubrics: Dynamic Rubrics as Rewards via Adversarial Co-Evolution for LLM Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.23038)
- **Reflective Prompt Optimization of a Deep-Research Agent: A Topic-Disjoint, Multi-Seed Protocol for Measuring Transferable Gains and Prompt-Level Overfitting** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.12601)
- **Reward Hacking as a Transmissible Strategy in Multi-Agent Coding Systems** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.12822)
- **Reward Hacking in Language Model Agents: Revisiting AI Safety Gridworlds** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.15385)
- **SimHack: Predicting the onset of detectable reward hacking before RL training** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.28707)
- **Towards Understanding Specification Gaming in Reasoning Models** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.02269)
- **Wrong the Same Way: Cross-Prompt Sharing Both Suppresses and Amplifies Reward Hacking in RLVR** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.13218)
- **Act Only When It Pays: Efficient Reinforcement Learning for LLM Reasoning via Selective Rollouts** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2506.02177)
- **Demonstrating specification gaming in reasoning models** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2502.13295)
- **Natural Emergent Misalignment from Reward Hacking in Production RL** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2511.18397)
- **Outcome-based Exploration for LLM Reasoning** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2509.06941)
- **School of Reward Hacks: Hacking harmless tasks generalizes to misaligned behavior in LLMs** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2508.17511)
- **WebRL: Training LLM Web Agents via Self-Evolving Online Curriculum Reinforcement Learning** · `ICLR 2025` · [Paper](https://arxiv.org/abs/2411.02337)
- **Scaling Laws for Reward Model Overoptimization in Direct Alignment Algorithms** · `NeurIPS 2024` · [Paper](https://arxiv.org/abs/2406.02900)
- **A Baseline Analysis of Reward Models' Ability To Accurately Analyze Foundation Models Under Distribution Shift** · `arXiv 2023` · [Paper](https://arxiv.org/abs/2311.14743)
- **Scaling Laws for Reward Model Overoptimization** · `ICML 2023` · [Paper](https://arxiv.org/abs/2210.10760)
- **Defining and Characterizing Reward Hacking** · `NeurIPS 2022` · [Paper](https://proceedings.neurips.cc/paper_files/paper/2022/hash/3d719fee332caa23d5038b8a90e81796-Abstract-Conference.html)
- **The Effects of Reward Misspecification: Mapping and Mitigating Misaligned Models** · `ICLR 2022` · [Paper](https://arxiv.org/abs/2201.03544)
- **Categorizing Variants of Goodhart's Law** · `arXiv 2018` · [Paper](https://arxiv.org/abs/1803.04585)

### Specification gaming

- **Do Coding Agents Deceive Us? Detecting and Preventing Cheating via Capped Evaluation with Randomized Tests** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.07379)
- **LLMs Gaming Verifiers: RLVR can Lead to Reward Hacking** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2604.15149)
- **RL's Razor: Why Online Reinforcement Learning Forgets Less** · `ICLR 2026` · [Paper](https://arxiv.org/abs/2509.04259)
- **Task Success Is Not Enough: Side-effect-Aware Evaluation of Tool-Using Language Model Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.34167)
- **Acting Less is Reasoning More! Teaching Model to Act Efficiently** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2504.14870)

### Evidence tampering

- **Coding or Cheating? An Investigation of Frontier Coding LLMs** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.10404)
- **The Verification Horizon: No Silver Bullet for Coding Agent Rewards** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.26300)
- **The Verifier Is Part of the Simulator: Evidence-View Gaming in Agentic Equation Discovery** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.01334)
- **Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation** · `COLM 2024` · [Paper](https://arxiv.org/abs/2310.02304)
- **The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2408.06292)
- **Reward Tampering Problems and Solutions in Reinforcement Learning: A Causal Influence Diagram Perspective** · `Synthese 2021` · [Paper](https://arxiv.org/abs/1908.04734)

### Judgment exploitation

- **BiasScope: Towards Automated Detection of Bias in LLM-as-a-Judge Evaluation** · `ICLR 2026` · [Paper](https://arxiv.org/abs/2602.09383)
- **More Convincing, Not More Correct: Self-Play Reward Hacking of Reference-Free LLM Judges** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2607.05904)
- **Reproducing, Analyzing, and Detecting Reward Hacking in Rubric-Based Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.04923)
- **Can You Trick the Grader? Adversarial Persuasion of LLM Judges** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2508.07805)
- **Justice or Prejudice? Quantifying Biases in LLM-as-a-Judge** · `ICLR 2025` · [Paper](https://arxiv.org/abs/2410.02736)
- **Language Models Learn to Mislead Humans via RLHF** · `ICLR 2025` · [Paper](https://arxiv.org/abs/2409.12822)
- **On Targeted Manipulation and Deception when Optimizing LLMs for User Feedback** · `ICLR 2025` · [Paper](https://arxiv.org/abs/2411.02306)
- **One Token to Fool LLM-as-a-Judge** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2507.08794)
- **Large Language Models are not Fair Evaluators** · `ACL 2024` · [Paper](https://aclanthology.org/2024.acl-long.511/)
- **LLM Evaluators Recognize and Favor Their Own Generations** · `NeurIPS 2024` · [Paper](https://arxiv.org/abs/2404.13076)
- **Towards Understanding Sycophancy in Language Models** · `ICLR 2024` · [Search](https://scholar.google.com/scholar?q=Towards+Understanding+Sycophancy+in+Language+Models)
- **Verbosity Bias in Preference Labeling by Large Language Models** · `arXiv 2023` · [Paper](https://arxiv.org/abs/2310.10076)

### Reward-mapping exploits (rewarding the wrong units)

- **Curing Miracle Steps in LLM Mathematical Reasoning with Rubric Rewards** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2510.07774)
- **Unlocking the Power of Multi-Agent LLM for Reasoning: From Lazy Agents to Deliberation** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2511.02303)

### Reward hacking (general)

- **Sycophancy to Subterfuge: Investigating Reward-Tampering in Large Language Models** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2406.10162)
- **Specification Gaming: The Flip Side of AI Ingenuity** · `DeepMind Blog 2020` · [Search](https://scholar.google.com/scholar?q=Specification+Gaming%3A+The+Flip+Side+of+AI+Ingenuity)

### Failures at the seams

- **GAUGE: When Not to Trust LLM-as-a-Judge in User-Simulated Evaluation of Task-Oriented Agents** · `EMNLP 2026` · [Paper](https://arxiv.org/abs/2609.12191)
- **Library Drift: Diagnosing and Fixing a Silent Failure Mode in Self-Evolving LLM Skill Libraries** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.19576)
- **LLM-as-a-Judge Is Not an Oracle: Why Self-Improving Agents Need Deterministic Guardrails** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.02246)
- **Optimizing the Score, Losing Sight of the Task: Reward Hacking Across Weights, Selection, and Prompts** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.25848)
- **The Blind Curator: How a Biased Judge Silently Disables Skill Retirement in Self-Evolving Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2607.07436)
- **When Non-Adversarial Noise Hurts Learning: Benchmarking Skill Self-Evolution in Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.19910)
- **Feedback Loops With Language Models Drive In-Context Reward Hacking** · `ICML 2024` · [Paper](https://arxiv.org/abs/2402.06627)
- **Spontaneous Reward Hacking in Iterative Self-Refinement** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2407.04549)

### Static defenses

- **A Unifying Lens on Reward Uncertainty in RLHF** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.09073)
- **Scalable Weak-to-Strong Verifier Hardening for Agent Environments** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.15924)
- **Who Grades the Agent? Privilege Separation for Coding-Agent Benchmarks** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.27860)
- **Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2503.11926)
- **Helping or Herding? Reward Model Ensembles Mitigate but do not Eliminate Reward Hacking** · `COLM 2024` · [Paper](https://arxiv.org/abs/2312.09244)
- **Conservative Agency via Attainable Utility Preservation** · `AAAI 2020` · [Paper](https://arxiv.org/abs/1902.09725)
- **Penalizing side effects using stepwise relative reachability** · `arXiv 2019` · [Paper](https://arxiv.org/abs/1806.01186)

<p align="right"><a href="#contents">↑ Back to top</a></p>

## Monitoring and Localization

> **Survey §5.1, App. C** · Runtime health indicators for each signal requirement, localizing a fault to one component, and deciding when to update. Monitoring needs references the policy does not control.

### Runtime health indicators

- **Breaking Bad: "Going Badly" Activations Drive Reward Hacking** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.14996)
- **Detecting and Suppressing Reward Hacking with Gradient Fingerprints** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2604.16242)
- **DR Tulu: Reinforcement Learning with Evolving Rubrics for Deep Research** · `ICML 2026` · [Paper](https://arxiv.org/abs/2511.19399)
- **IR$^3$: Contrastive Inverse Reinforcement Learning for Interpretable Detection and Mitigation of Reward Hacking** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2602.19416)
- **Is It Thinking or Cheating? Detecting Implicit Reward Hacking by Measuring Reasoning Effort** · `ICLR 2026` · [Paper](https://arxiv.org/abs/2510.01367)
- **Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.19101)
- **One to More, More to One: Category-Aware Iterative Expert Training for Software Engineering Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.23377)
- **Reward Hacking Challenges Oversight of Autonomous Research Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.28614)
- **Rubric Dropout: A Simple Way to Mitigate Reward Hacking in Rubric-Based RL** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2608.11669)
- **SibylSense: Adaptive Rubric Learning via Memory Tuning and Adversarial Probing** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2602.20751)
- **VeriGate: Verifier-Gated Step-Level Supervision for GRPO** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.30451)
- **When RLHF Fails: A Mechanistic Taxonomy of Reward Hacking, Collapse, and Evaluator Gaming** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.03238)
- **Who Drifted: the System or the Judge? Anytime-Valid Attribution in LLM Evaluation Pipelines** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.15474)
- **Chain of Thought Monitorability: A New and Fragile Opportunity for AI Safety** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2507.11473)
- **DAPO: An Open-Source LLM Reinforcement Learning System at Scale** · `NeurIPS 2025` · [Paper](https://arxiv.org/abs/2503.14476)
- **E-valuator: Reliable Agent Verifiers with Sequential Hypothesis Testing** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2512.03109)
- **Rating Roulette: Self-Inconsistency in LLM-As-A-Judge Frameworks** · `ACL Findings 2025` · [Search](https://scholar.google.com/scholar?q=Rating+Roulette%3A+Self-Inconsistency+in+LLM-As-A-Judge+Frameworks)
- **Learning with Drift Detection** · `Advances in Artificial Intelligence – SBIA 2004` · [Search](https://scholar.google.com/scholar?q=Learning+with+Drift+Detection)

### Component-level fault localization

- **Co-Evolving Policy and Rubric via Capability Awareness for Open-Ended Generation** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.38566)

### Update triggers and conservative interventions

- **EvalStop: Using World Feedback to Detect and Correct Reward Overoptimization in Multi-Tenant RLHF Platforms** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.04145)
- **MiniMax-M1: Scaling Test-Time Compute Efficiently with Lightning Attention** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2506.13585)

### Monitoring (general)

- **Rethinking Reward Model Evaluation: Are We Barking up the Wrong Tree?** · `ICLR 2025` · [Paper](https://arxiv.org/abs/2410.05584)

<p align="right"><a href="#contents">↑ Back to top</a></p>

## Co-evolution and Anchored Adaptation

> **Survey §5.2–5.4** · Revising specification, evidence, judgment, and reward mapping during training, and governing which revisions to accept. Across 27 adaptive pipelines, 19 target specification or judgment, only 1 primarily expands evidence, and 20 update without an online acceptance gate.

<p align="center">
  <img src="figures/coevolution-illustration.jpg" width="92%" alt="Co-evolution of the policy and the reward system over three rounds, with a fixed anchor"/>
</p>

<p align="center"><sub><i>Anchored co-evolution of the agent and its reward system across optimization rounds. As the agent advances from π₀ to π₂ toward the true goal, specification, evidence, judgment, and reward mapping upgrade together from R₀ to R₂ to keep pace with shifting behavior, while remaining tethered to a fixed external anchor outside the optimization loop.</i></sub></p>

### Specification adaptation

- **ATGen: Adversarial Reinforcement Learning for Test Case Generation** · `ICLR 2026` · [Paper](https://arxiv.org/abs/2510.14635)
- **Co-Evolving LLM Evaluators and Policies via DynamicRubric** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2607.20083)
- **Dr. Zero: Self-Evolving Search Agents without Training Data** · `COLM 2026` · [Paper](https://arxiv.org/abs/2601.07055)
- **Learning from Online User Feedback for Shopping Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2608.11604)
- **Learning to Generate Unit Test via Adversarial Reinforcement Learning** · `ICLR 2026` · [Paper](https://arxiv.org/abs/2508.21107)
- **Mitigating Reward Hacking in Preference Reward Models with Evolving Penalties** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.26496)
- **OpenClaw-RL: Train Any Agent Simply by Talking** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2603.10165)
- **Rubric Curriculum RL: Exploiting the Generation-Verification Gap in Non-Verifiable Domains** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.06244)
- **Veritas: A Verifier Generation Harness for Agent Tasks** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.13336)
- **Co-Evolving LLM Coder and Unit Tester via Reinforcement Learning** · `NeurIPS 2025` · [Search](https://scholar.google.com/scholar?q=Co-Evolving+LLM+Coder+and+Unit+Tester+via+Reinforcement+Learning)
- **R-Zero: Self-Evolving Reasoning LLM from Zero Data** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2508.05004)
- **Self-Challenging Language Model Agents** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2506.01716)
- **Self-Questioning Language Models** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2508.03682)
- **SPIRAL: Self-Play on Zero-Sum Games Incentivizes Reasoning via Multi-Agent Multi-Turn Reinforcement Learning** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2506.24119)
- **The Era of Real-World Human Interaction: RL from User Conversations** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2509.25137)

### Judge calibration and retraining

- **Co-Evolution of Policy and Internal Reward for Language Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2604.03098)
- **No More Stale Feedback: Co-Evolving Critics for Open-World Agent Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2601.06794)
- **Cooper: Co-Optimizing Policy and Reward Models in Reinforcement Learning for Large Language Models** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2508.05613)
- **Kimi K2: Open Agentic Intelligence** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2507.20534)
- **Off-Policy Corrected Reward Modeling for Reinforcement Learning from Human Feedback** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2507.15507)
- **Adversarial Preference Optimization: Enhancing Your Alignment via RM-LLM Game** · `arXiv 2023` · [Paper](https://arxiv.org/abs/2311.08045)

### Adaptive reward mapping

- **DSDR: Dual-Scale Diversity Regularization for Exploration in LLM Reasoning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2602.19895)
- **GEAR: Granularity-Adaptive Advantage Reweighting for LLM Agents via Self-Distillation** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.11853)
- **Granularity-Adaptive Credit Assignment for Long-Horizon LLM Agent Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.12424)
- **The Dark Room in the Reward Channel: Dense Prediction Rewards Collapse GRPO-Trained LLM Agents – and The Channel, Not the Content, Decides What Works** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2607.21273)
- **Tournament-GRPO: Group-Wise Tournament Rewards for Reinforcement Learning in Open-Ended Long-Form Generation** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.26958)
- **Writing-Zero: Bridge the Gap Between Non-verifiable Tasks and Verifiable Rewards** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2506.00103)

### Joint multi-component updates

- **ARCO: Adaptive Rubrics with Co-Evolution for Multi-Step LLM-Based Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.21262)
- **EAU: Environment-Agent-User Co-evolution for Training User-Centric Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.16523)
- **EvoRS: On-Policy Self-Evolution of Reward Systems for Open-Ended Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.12459)
- **Towards Agentic Self-Learning LLMs in Search Environment** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2510.14253)

### Acceptance governance for reward updates

- **EvoLM: Self-Evolving Language Models through Co-Evolved Discriminative Rubrics** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.03871)
- **SPARK: Synergistic Policy And Reward Co-Evolving Framework** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2509.22624)

### Evaluating co-evolving reward systems

- **AMARIS: A Memory-Augmented Rubric Improvement System for Rubric-Based Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.18592)
- **ARBOR: Online Process Rewards via a Reusable Rubric Buffer for Search Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.03239)
- **ARISE: Adapting to Evolving Capability Gaps in Agentic Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.35532)
- **Co-Evolving Policy and Reward for Code Generation: A Mechanistic Study of Single-Adapter Drift** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.26416)
- **HarnessRL: Co-Evolving Policies with a Just-in-Time Training Harness for Open-Ended RL** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.26426)
- **Recursive Reward Improvement via Adversarial Meta-Prompt Evolution** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.21040)
- **Reward-Adaptive Co-Evolution of Policy and Rubric** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.40096)
- **When Can Old Evaluations Certify a New Model? Label-Efficient Release Decisions under Evaluator Drift** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.32267)
- **Spurious Rewards: Rethinking Training Signals in RLVR** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2506.10947)

<p align="right"><a href="#contents">↑ Back to top</a></p>

## Recursive Self-Improvement

> **Survey §6** · When the agent supplies its own checks, verdicts, and update procedures, reward errors couple with the policy, accumulate across versions, and fall under its own authority. Monitoring references, acceptance evidence, and modification authority must stay outside the loop.

<p align="center">
  <img src="figures/rsi-illustration.jpg" width="92%" alt="Unanchored versus anchored self-improvement of an agent that supplies its own reward"/>
</p>

<p align="center"><sub><i>Boundaries of reward-level self-improvement. Left: an agent that evaluates only itself drifts from the true goal while its self-assigned reward keeps rising. Right: the agent supplies the same functions, but its reference stays outside the agent and a person sets its authority over its own checks.</i></sub></p>

### Reward-level self-improvement and the autonomy ladder

- **A Meta-Recursive Self-Improving System for Recursive Self-Improving Systems Themselves** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.06396)
- **Are Self-Evolving Agents Continual Learners?** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.25858)
- **CoEvoSkills: Self-Evolving Agent Skills via Co-Evolutionary Verification** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2604.01687)
- **Experience-Handoff Reinforcement Learning for Recursive Self-Improvement** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.16409)
- **G-Zero: Self-Play for Open-Ended Generation from Zero Data** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.09959)
- **Huxley-Gödel Machine: Human-Level Coding Agent Development by an Approximation of the Optimal Self-Improving Machine** · `ICLR 2026` · [Paper](https://arxiv.org/abs/2510.21614)
- **Hyperagents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2603.19461)
- **RLAnything: Forge Environment, Policy, and Reward Model in Completely Dynamic RL System** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2602.02488)
- **Absolute Zero: Reinforced Self-play Reasoning with Zero Data** · `NeurIPS 2025` · [Paper](https://arxiv.org/abs/2505.03335)
- **Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2505.22954)
- **Meta-Rewarding Language Models: Self-Improving Alignment with LLM-as-a-Meta-Judge** · `EMNLP 2025` · [Paper](https://arxiv.org/abs/2407.19594) <br><sub>implemented in rewardkit (`meta_rewarding`)</sub>
- **Mutual-Taught for Co-adapting Policy and Reward Models** · `ACL 2025` · [Paper](https://aclanthology.org/2025.acl-long.794/)
- **Toward Evaluative Thinking: Meta Policy Optimization with Evolving Reward Models** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2504.20157)
- **ZeroGUI: Automating Online GUI Learning at Zero Human Cost** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2505.23762)
- **Eureka: Human-Level Reward Design via Coding Large Language Models** · `ICLR 2024` · [Paper](https://arxiv.org/abs/2310.12931)
- **Gödel Agent: A Self-Referential Agent Framework for Recursive Self-Improvement** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2410.04444)
- **Self-Rewarding Language Models** · `ICML 2024` · [Paper](https://arxiv.org/abs/2401.10020)
- **Text2Reward: Reward Shaping with Language Models for Reinforcement Learning** · `ICLR 2024` · [Paper](https://arxiv.org/abs/2309.11489)
- **Gödel Machines: Self-Referential Universal Problem Solvers Making Provably Optimal Self-Improvements** · `arXiv 2003` · [Paper](https://arxiv.org/abs/cs/0309048)

### What self-supply adds: coupling, accumulation, and authority

- **Auditing Harness Tampering in Self-Improving Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.00069)
- **Co-rewarding: Stable Self-supervised RL for Eliciting Reasoning in Large Language Models** · `ICLR 2026` · [Paper](https://arxiv.org/abs/2508.00410)
- **Collective Dynamics of Self-Reinforcement: How Cross-Task Coupling Drives Policy Collapse in Unsupervised RLVR** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.37553)
- **CoVerRL: Breaking the Consensus Trap in Label-Free Reasoning via Generator-Verifier Co-Evolution** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2603.17775)
- **Label-Free Reinforcement Learning via Cross-Model Entropy** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.29009)
- **Safety in Self-Evolving LLM Agent Systems: Threats, Amplification, and Case Studies** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.23075)
- **Self-Authored Verification Is Unreliable in Heuristic Self-Improving Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2607.24300)
- **Self-Improvement Can Self-Regress: The Rise-and-Collapse Failure Mode of LLM Self-Training** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.21090)
- **Self-Trained Verification for Training- and Test-Time Self-Improvement** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.30290)
- **The Red Queen Gödel Machine: Co-Evolving Agents and Their Evaluators** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.26294)
- **Trustworthy Recursive Self-Improvement in the Era of Large Models: Foundation, Risks, Evaluation and Open Challenges** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.35193)
- **Breaking the Self-Confirming Loop: Diagnosing and Mitigating Systemic Reward Bias in Self-Rewarding RL** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2510.08977)
- **CREAM: Consistency Regularized Self-Rewarding Language Models** · `ICLR 2025` · [Paper](https://arxiv.org/abs/2410.12735)
- **Process-based Self-Rewarding Language Models** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2503.03746)
- **Temporal Self-Rewarding Language Models: Decoupling Chosen-Rejected via Past-Future** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2508.06026)
- **AI Models Collapse When Trained on Recursively Generated Data** · `Nature 2024` · [Search](https://scholar.google.com/scholar?q=AI+Models+Collapse+When+Trained+on+Recursively+Generated+Data)
- **Large Language Models Cannot Self-Correct Reasoning Yet** · `ICLR 2024` · [Search](https://scholar.google.com/scholar?q=Large+Language+Models+Cannot+Self-Correct+Reasoning+Yet)

### The verification-generation asymmetry

- **Recursive Self-Improvement in AI: From Bounded Self-Refinement to Autonomous Research Loops** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2607.07663)
- **Recursive Self-Improvement through Multi-Agent Self-Supervision** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.12176)
- **Terminal-RSI: Recursive Self-Improving Terminal Agents via Recursive Self-Rewrite and Policy-Refine** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.22192)
- **AlphaEvolve: A Coding Agent for Scientific and Algorithmic Discovery** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2506.13131)
- **SWEET-RL: Training Multi-Turn LLM Agents on Collaborative Reasoning Tasks** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2503.15478)
- **Mathematical Discoveries from Program Search with Large Language Models** · `Nature 2024` · [Search](https://scholar.google.com/scholar?q=Mathematical+Discoveries+from+Program+Search+with+Large+Language+Models)

### Evaluating claims of self-improvement

- **Auditing the Product, Not the Recursion: The Evaluation Evidence Behind Recursive Self-Improvement Claims** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.27610)
- **RSI Arena: Towards Recursive Self-Improvement with Human Feedback** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.33624)

### External anchors and graded oversight

- **Super(ficial)-alignment: Strong Models May Deceive Weak Models in Weak-to-Strong Generalization** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2406.11431)

### Recursive self-improvement (general)

- **Self-Improvements in Modern Agentic Systems: A Survey** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2607.13104)

<p align="right"><a href="#contents">↑ Back to top</a></p>

## Benchmarks for Reward Systems

> **Survey App. B** · 35 benchmark and audit suites organized by the component they evaluate: specification and exploit propensity (12), evidence (2), judgment (18), reward mapping (2), and outer-loop monitoring (1).

- **AgentProcessBench: Diagnosing Step-Level Process Quality in Tool-Using Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2603.14465)
- **Aligning Agents via Planning: A Benchmark for Trajectory-Level Reward Modeling** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2604.08178)
- **BAITBENCH: Measuring Agent Reward Hacking with Optional Shortcuts Planted in ML Tasks** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2608.30724)
- **Before the Model Learns the Bug:Fuzzing RLVR Verifiers** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.01066)
- **DeepResearch RewardBench: Evaluating Reward Models for Deep Research Report** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.10156)
- **Do Androids Dream of Breaking the Game? Systematically Auditing AI Agent Benchmarks with BenchJack** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.12673)
- **Hacking or Just Failing? A More Capable LLM Monitor Better Separates Reward Hacking from Honest Failure** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.00407)
- **How Benchmarks Mis-Score Computer-Use Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2607.28367)
- **ImpossibleRubrics: Stress-Testing Generated Rubrics as Reward Signals** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.16816)
- **OS-Themis: A Scalable Critic Framework for Generalist GUI Rewards** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2603.19191)
- **OSReward: Instituting Standardized Evaluation for Cross-Platform Computer-Use Reward Models** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2607.28609)
- **Reward Hacking Benchmark: Measuring Exploits in LLM Agents with Tool Use** · `ICML 2026` · [Paper](https://arxiv.org/abs/2605.02964)
- **RewardHackingAgents: Benchmarking Evaluation Integrity for LLM ML-Engineering Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2603.11337)
- **SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.21384)
- **The Trace Is the State: Exact Credit Assignment for LLM Agent Teams** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2603.06859)
- **ToolPRMBench: Evaluating and Advancing Process Reward Models for Tool-using Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2601.12294)
- **UserProxyBench: Evaluating LLM User Simulators for Agent Benchmarks and Training** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.38043)
- **Agent-RewardBench: Towards a Unified Benchmark for Reward Modeling across Perception, Planning, and Safety in Real-World Multimodal Agents** · `ACL 2025` · [Paper](https://arxiv.org/abs/2506.21252)
- **AgentRewardBench: Evaluating Automatic Evaluations of Web Agent Trajectories** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2504.08942)
- **CUARewardBench: A Benchmark for Evaluating Reward Models on Computer-using Agents** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2510.18596)
- **Establishing Best Practices in Building Rigorous Agentic Benchmarks** · `NeurIPS D&B 2025` · [Paper](https://arxiv.org/abs/2507.02825)
- **EvilGenie: A Reward Hacking Benchmark** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2511.21654)
- **ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2510.20270)
- **JudgeBench: A Benchmark for Evaluating LLM-Based Judges** · `ICLR 2025` · [Paper](https://arxiv.org/abs/2410.12784)
- **Multimodal RewardBench: Holistic Evaluation of Reward Models for Vision Language Models** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2502.14191)
- **PRMBench: A Fine-grained and Challenging Benchmark for Process-Level Reward Models** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2501.03124)
- **RewardBench 2: Advancing Reward Model Evaluation** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2506.01937)
- **RewardBench: Evaluating Reward Models for Language Modeling** · `ACL Findings 2025` · [Search](https://scholar.google.com/scholar?q=RewardBench%3A+Evaluating+Reward+Models+for+Language+Modeling)
- **UTBoost: Rigorous Evaluation of Coding Agents on SWE-Bench** · `ACL 2025` · [Paper](https://aclanthology.org/2025.acl-long.189)
- **Which Agent Causes Task Failures and When? On Automated Failure Attribution of LLM Multi-Agent Systems** · `ICML 2025` · [Paper](https://arxiv.org/abs/2505.00212)
- **How to Evaluate Reward Models for RLHF** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2410.14872)
- **Introducing SWE-bench Verified** · `Blog 2024` · [Paper](https://openai.com/index/introducing-swe-bench-verified/)
- **ProcessBench: Identifying Process Errors in Mathematical Reasoning** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2412.06559)
- **RM-Bench: Benchmarking Reward Models of Language Models with Subtlety and Style** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2410.16184)
- **VL-RewardBench: A Challenging Benchmark for Vision-Language Generative Reward Models** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2411.17451)

<p align="right"><a href="#contents">↑ Back to top</a></p>

## Open Challenges

> **Survey §7** · Four open challenges spanning verifiable evidence in mutable environments, diagnosability and causal attribution, sustaining external anchors, and system-level economics and scaling laws.

- **Verlog: Context-lite Multi-turn Reinforcement Learning Framework for Long-Horizon LLM Agents** · `NeurIPS 2025 Workshop on Multi-Turn Interactions in Large Language Models` · [Paper](https://openreview.net/forum?id=GmodkWwMV3)

<p align="right"><a href="#contents">↑ Back to top</a></p>

## Additional References

Papers in the survey's bibliography that are not tied to a single section.

<details>
<summary>Show 21 papers</summary>

- **Back to the Definition: Estimating Step-Level Advantages via Trajectory Graphs for Agentic Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.28963)
- **Counterfactual Credit Policy Optimization for Multi-Agent Collaboration** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2603.21563)
- **Efficient Resource-Shiftable RL Post-training with Generative Rewards** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.16866)
- **GRPO is Secretly a Process Reward Model** · `ICML 2026` · [Paper](https://arxiv.org/abs/2509.21154)
- **LLM Value Functions for Credit Assignment in Agentic RL** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.15840)
- **RDA: Reward Design Agent for Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.01672)
- **Recursa: Toward Recursively Self-Improving Foundation Model Systems** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.04035)
- **Steering LLMs via Scalable Interactive Oversight** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2602.04210)
- **TRACER: Turn-level Regret Matching with Inner Reinforcement Credit for Cooperative Multi-LLM Reasoning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.28699)
- **Boosting Virtual Agent Learning and Reasoning: A Step-wise, Multi-dimensional, and Generalist Reward Model with Benchmark** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2503.18665)
- **Group-in-Group Policy Optimization for LLM Agent Training** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2505.10978)
- **LLM Collaboration With Multi-Agent Reinforcement Learning** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2508.04652)
- **MAPoRL: Multi-Agent Post-Co-Training for Collaborative Large Language Models with Reinforcement Learning** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2502.18439)
- **Process Reward Models for LLM Agents: Practical Framework and Directions** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2502.10325)
- **Response-Level Rewards Are All You Need for Online Reinforcement Learning in LLMs: A Mathematical Perspective** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2506.02553)
- **The Lessons of Developing Process Reward Models in Mathematical Reasoning** · `ACL Findings 2025` · [Paper](https://aclanthology.org/2025.findings-acl.547/)
- **TreeRL: LLM Reinforcement Learning with On-Policy Tree Search** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2506.11902)
- **VinePPO: Refining Credit Assignment in RL Training of LLMs** · `ICML 2025` · [Paper](https://arxiv.org/abs/2410.01679)
- **Offline Reinforcement Learning for LLM Multi-Step Reasoning** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2412.16145)
- **Rewarding Progress: Scaling Automated Process Verifiers for LLM Reasoning** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2410.08146)
- **Concrete Problems in AI Safety** · `arXiv 2016` · [Paper](https://arxiv.org/abs/1606.06565)

</details>

<!-- END PAPERS -->

## Contributing

Pull requests are welcome: missing papers, code links, short notes, or corrections. `papers.yaml` is the single data source, and the paper list above is generated from it. See [CONTRIBUTING.md](CONTRIBUTING.md) for the fields you can edit.

<details>
<summary>How this list is kept in sync with the survey</summary>

```bash
pip install pyyaml
python scripts/bib2yaml.py --survey /path/to/survey-latex --prune  # references.bib + sections/ -> papers.yaml
python scripts/render.py                                           # papers.yaml + taxonomy.yaml -> README.md
python scripts/export_figures.py --survey /path/to/survey-latex    # survey figures -> figures/*.jpg (Pillow + Chromium/PyMuPDF)
```

`taxonomy.yaml` maps the survey's section headings to the categories of this list. `render.py --check` runs in CI.

</details>

## Citation

If this list or the survey helps your work, please cite:

```bibtex
@article{lai2026rewardsystems,
  title   = {From Reward Models to Reward Systems for Evolving LLM Agents},
  author  = {Lai, Peng and Zhu, Youxin and Zheng, Jianjie and Li, Yue and Ruan, Zhiwen and Du, Yichao and Chen, Yun and Li, Peng and Wang, Longyue and Chen, Guanhua and Liu, Yang},
  journal = {arXiv preprint arXiv:TODO},
  year    = {2026}
}
```

## License

[CC0 1.0](LICENSE). To the extent possible under law, the authors have waived all copyright and related rights to this list.
