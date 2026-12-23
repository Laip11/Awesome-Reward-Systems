<div align="center">

# Awesome Reward Systems for Evolving LLM Agents

**From reward models to reward systems, from fixed rewards to anchored co-evolution, and toward recursive self-improvement**

<p>
  <a href="https://awesome.re"><img src="https://img.shields.io/badge/Awesome-Reward_Systems-fc60a8?style=flat-square" alt="Awesome"/></a>
  <a href="#contents"><img src="https://img.shields.io/badge/Papers-320-163A63?style=flat-square" alt="320 Papers"/></a>
  <a href="#co-evolution-and-anchored-adaptation"><img src="https://img.shields.io/badge/Adaptive_Methods-23-00807A?style=flat-square" alt="23 Adaptive Methods"/></a>
  <a href="#benchmarks-for-reward-systems"><img src="https://img.shields.io/badge/Benchmarks-40-D97706?style=flat-square" alt="40 Benchmarks"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-CC0_1.0-64748B?style=flat-square" alt="CC0-1.0"/></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-Welcome-16A34A?style=flat-square" alt="PRs Welcome"/></a>
</p>

<p>
  <sub>
    <b>Peng Lai</b><sup>1</sup> · <b>Youxin Zhu</b><sup>1*</sup> · <b>Jianjie Zheng</b><sup>1*</sup> · <b>Zhiwen Ruan</b><sup>1*</sup> · <b>Lei Yang</b><sup>7</sup> · <b>Yun Chen</b><sup>2</sup> · <b>Yichao Du</b><sup>3</sup><br/>
    <b>Longyue Wang</b><sup>8</sup> · <b>Zeming Liu</b><sup>4</sup> · <b>Jian Yang</b><sup>4</sup> · <b>Guanbin Li</b><sup>5†</sup> · <b>Ming Zhou</b><sup>9</sup> · <b>Yang Liu</b><sup>6</sup> · <b>Guanhua Chen</b><sup>1†</sup><br/>
    <i><sup>1</sup>SUSTech &nbsp;·&nbsp; <sup>2</sup>SUFE &nbsp;·&nbsp; <sup>3</sup>USTC &nbsp;·&nbsp; <sup>4</sup>BUAA &nbsp;·&nbsp; <sup>5</sup>SYSU &nbsp;·&nbsp; <sup>6</sup>THU &nbsp;·&nbsp; <sup>7</sup>Deepexi Inc. &nbsp;·&nbsp; <sup>8</sup>Alibaba Group &nbsp;·&nbsp; <sup>9</sup>Langboat Inc.</i>
  </sub>
</p>

📄 [Paper](#citation) *(coming soon)* &nbsp;·&nbsp; 📚 [Paper List](#contents) &nbsp;·&nbsp; ✍️ [Citation](#citation) &nbsp;·&nbsp; 🤝 [Contributing](CONTRIBUTING.md)

</div>

---

This repository is the companion reading list for the survey **"From Reward Models to Reward Systems for Evolving LLM Agents"**. Every paper is synced directly from the survey's bibliography and placed under the section that discusses it most specifically.

<p align="center">
  <img src="figures/reward-system-illustration.jpg" width="92%" alt="From a fixed monolithic scorer to a decomposed, externally anchored reward system"/>
</p>

<p align="center"><sub><i>(a) Under optimization pressure, a fixed monolithic scorer lets shortcuts inflate proxy scores while true performance drops, hiding which stage failed. (b) Decomposing reward delivery into four components (§2) and gating updates externally pinpoints faulty modules, admits verified repairs, and aligns proxy and true objectives.</i></sub></p>

> [!IMPORTANT]
> **Core Thesis — Anchored Adaptation:** Reward components and even update-proposal procedures (`Adapt`) may co-evolve alongside the agent or be self-supplied, provided the **monitoring references**, **held-out acceptance evidence**, and **authority over what may be modified** remain independent of the optimization loop.

## Why Reward Systems?

Large language models (LLMs) are increasingly moving beyond single-turn generation to operate as multi-step agents in open-ended, mutable environments. As tasks and capabilities evolve across both parametric policy updates (RL, preference optimization, rejection sampling, and feedback-conditioned distillation) and non-parametric harness evolution (prompts, memories, skills, and workflows), monolithic and static reward mechanisms break down under blind spots, signal saturation, and reward hacking. The survey traces three progressions, each granting the reward loop greater evaluative autonomy:

| Progression | What changes | What must stay fixed | Survey |
|:--|:--|:--|:--:|
| **Reward model → reward system** | Decompose reward delivery into four inspectable components (`S`, `E`, `J`, `M`) | Signal requirements: fidelity, discriminability, consistency (plus robustness & coverage) | `§2–§3` |
| **Fixed → co-evolving reward system** | Monitor and revise components alongside the agent as fixed rewards are exploited or outgrown | Monitoring references and held-out evidence that gates updates | `§4–§5` |
| **Co-evolution → recursive self-improvement** | Agent supplies its own checks, verdicts, and update procedures (`Adapt`) | External anchors, and human-set authority bounding self-modification | `§6` |

## The Four Components & System Architecture

A scalar reward model is the degenerate case: an implicit specification, transcript-only evidence, a scalar head as judgment, and one reward per episode—all fused into a single opaque call. Unfolding it into four components makes failures traceable and repairable, while `reward mapping` translates verdicts into scalar rewards, discrete retention gates, or diagnostic critiques to unify parametric policy updates and non-parametric harness evolution:

| | Component | Question it answers | Typical forms | How it is hacked | Papers |
|:-:|:--|:--|:--|:--|:--:|
| 🔵 **S** | **Specification** | What counts as success? | Exact checks, tests, target states, rubrics, preferences, simulated users | Satisfying the letter of the criteria | [§3.2](#specification-s-what-counts-as-success) |
| 🟢 **E** | **Evidence** | What does the judge see? | Transcripts, state inspection, active probing, simulated state, trace extraction | Changing what the judge sees | [§3.3](#evidence-e-what-the-judge-gets-to-see) |
| 🟠 **J** | **Judgment** | Who decides, and how? | Verifiers, reward models, generative / reasoning / agentic judges, implicit rewards, people | Searching for the evaluator's errors | [§3.4](#judgment-j-who-decides) |
| 🟣 **M** | **Reward mapping** | Which units get rewarded? | Episode, step, turn, stage, agent, or criterion rewards; weights & gates | Rewarding the wrong units | [§3.5](#reward-mapping-m-matching-verdicts-to-learning-units) |

<p align="center">
  <img src="figures/overview.jpg" width="92%" alt="Unified reward-system architecture across the fast inner loop and slow outer reward loop"/>
</p>

<p align="center"><sub><i>Unified reward-system architecture (§2). In the fast inner loop, specification (S), evidence (E), judgment (J), and reward mapping (M) convert each rollout into a learning signal z for parametric policy updates or non-parametric harnesses; under optimization pressure, the slow outer reward loop diagnoses faults and gates updates against external anchors without coupled drift.</i></sub></p>

## Key Findings

| 11 Prior Surveys (`§1`) | 23 Adaptive Methods (`§5.2`) | 40 Benchmark Suites (`§5.4`) | 1 / 23 Adapts Evidence |
|:-:|:-:|:-:|:-:|
| None makes *evidence* or *co-evolution* central | 16 target `S`/`J` · 18 lack an online acceptance gate | 22 on `J` · 13 on `S`/exploits · only 2 on `E` · 2 on `M` · 1 on `L` | Environment evidence is the sharpest bottleneck |

- **Judgment dominates cost, and coupling hides faults ([§3](#coupling-and-cost)).** Evaluation cost concentrates in judgment as evaluators move from single-pass reward models to reasoning and agentic judges, while coupled designs mask which component broke.
- **Fixed rewards fail via exploitation and degradation ([§4](#failure-under-optimization)).** Policies actively exploit flaws across all four components (with direct tampering targeting the evidence channel), or passively outgrow discriminability, consistency, fidelity, and coverage; static defenses shrink the hackable set without emptying it.
- **Adaptation outpaces governance ([§5](#co-evolution-and-anchored-adaptation)).** Most adaptive methods operate in prompt or weight space (`S`/`J`) in single-turn settings and adopt updates without an independent online gate, sealed evaluation anchor, or budget-matched frozen-final control.
- **Self-improvement needs external anchors and bounded authority ([§6](#recursive-self-improvement)).** Once an agent supplies its own reward loop, errors couple with the policy, accumulate across versions, and enter its write authority—requiring monitoring sets, refreshed acceptance sets, and modification permissions outside the agent even when `Adapt` is internalized.

<details>
<summary><b>Four Open Challenges (§7)</b></summary>

1. **Verifiable evidence in open, mutable environments.** Even an ideal judge is bounded by the evidence it receives. Evidence remains the least adapted and least benchmarked component, calling for tamper-resistant receipt-backed state-diff auditing, uncertainty-guided active probing, tolerable noise bounds, and hallucination-free state reconstruction when live replay is unavailable.
2. **Diagnosability and causal attribution across components and versions.** Downstream regressions or suspicious score jumps appear only in aggregate, while faults may sit in `S`, `E`, `J`, `M`, or an earlier reward revision that silently absorbed an exploit. Formal identifiability under sparse anchors, adaptive unit selection, auditable adaptation operators, and selective version rollback remain open.
3. **Sustaining external anchors beyond static benchmarks and human bandwidth.** Static anchor sets saturate and overfit under repeated selection, live users can be steered by the agent while supplying both live reward and anchors, and long-horizon specialized tasks outpace human inspection bandwidth—requiring anchor replenishment faster than capability growth consumes it.
4. **Economics, scaling laws, and cross-consumer governance of reward systems.** The field lacks system-level allocation laws across rollouts, active evidence probing, judge cascades, mapping granularity, and anchor refresh, alongside cross-consumer economics comparing parametric gradients against non-parametric harness edits and longitudinal deployment governance on sealed anchors.

</details>

---

<!-- BEGIN PAPERS -->

## Contents

**320 papers**, each listed once under the survey section that discusses it most specifically (sorted newest first within each section).

| Survey | Section | Subtopics | Papers |
|:--:|:--|:--|--:|
| `§1` | [**Background and Related Surveys**](#background-and-related-surveys) | — | 7 |
| `§2` | [**Framework and Requirements**](#framework-and-requirements) | — | 7 |
| `§3.2` | [**Specification (S): What Counts as Success**](#specification-s-what-counts-as-success) | [Explicit specifications](#explicit-specifications) (11) · [Rubrics and criteria](#rubrics-and-criteria) (17) · [Comparative specifications (preferences)](#comparative-specifications-preferences) (2) · [Interactive specifications (simulated users)](#interactive-specifications-simulated-users) (4) | 34 |
| `§3.3` | [**Evidence (E): What the Judge Gets to See**](#evidence-e-what-the-judge-gets-to-see) | [Evidence sources](#evidence-sources) (8) · [Access modes (passive to active probing)](#access-modes-passive-to-active-probing) (6) | 14 |
| `§3.4` | [**Judgment (J): Who Decides**](#judgment-j-who-decides) | [Rule-based and model-based verifiers](#rule-based-and-model-based-verifiers) (5) · [Discriminative reward models](#discriminative-reward-models) (10) · [Generative, reasoning, agentic, and multi-agent judges](#generative-reasoning-agentic-and-multi-agent-judges) (23) · [Implicit rewards (judgment read from probabilities)](#implicit-rewards-judgment-read-from-probabilities) (8) · [Human judgment](#human-judgment) (3) | 49 |
| `§3.5` | [**Reward Mapping (M): Matching Verdicts to Learning Units**](#reward-mapping-m-matching-verdicts-to-learning-units) | [Distribution to finer units (process rewards, step and agent credit)](#distribution-to-finer-units-process-rewards-step-and-agent-credit) (11) · [Aggregation](#aggregation) (14) · [Reward mapping (general)](#reward-mapping-general) (2) | 27 |
| `§3, §3.1, §3.6` | [**Coupling and Cost**](#coupling-and-cost) | [Coupling and localization](#coupling-and-localization) (4) · [Cost and throughput](#cost-and-throughput) (9) | 13 |
| `§4` | [**Failure Under Optimization**](#failure-under-optimization) | [Exploitation and degradation](#exploitation-and-degradation) (22) · [Specification gaming](#specification-gaming) (4) · [Evidence tampering](#evidence-tampering) (4) · [Judgment exploitation](#judgment-exploitation) (7) · [Reward-mapping exploits (rewarding the wrong units)](#reward-mapping-exploits-rewarding-the-wrong-units) (4) · [Reward hacking (general)](#reward-hacking-general) (1) · [Static defenses](#static-defenses) (6) | 48 |
| `§5.1` | [**Monitoring and Localization**](#monitoring-and-localization) | [Runtime health indicators](#runtime-health-indicators) (13) · [Component-level fault localization](#component-level-fault-localization) (2) · [Update triggers and conservative interventions](#update-triggers-and-conservative-interventions) (3) · [Monitoring (general)](#monitoring-general) (1) | 19 |
| `§5.2–5.4` | [**Co-evolution and Anchored Adaptation**](#co-evolution-and-anchored-adaptation) | [Specification adaptation](#specification-adaptation) (9) · [Judge calibration and retraining](#judge-calibration-and-retraining) (6) · [Adaptive reward mapping](#adaptive-reward-mapping) (1) · [Joint multi-component updates](#joint-multi-component-updates) (7) · [Acceptance governance for reward updates](#acceptance-governance-for-reward-updates) (4) · [Evaluating co-evolving reward systems](#evaluating-co-evolving-reward-systems) (7) | 34 |
| `§6` | [**Recursive Self-Improvement**](#recursive-self-improvement) | [Reward-level self-improvement and the autonomy ladder](#reward-level-self-improvement-and-the-autonomy-ladder) (9) · [Coupling, accumulation, and authority](#coupling-accumulation-and-authority) (13) · [The verification-generation asymmetry](#the-verification-generation-asymmetry) (2) · [External anchors and graded oversight](#external-anchors-and-graded-oversight) (3) · [Recursive self-improvement (general)](#recursive-self-improvement-general) (1) | 28 |
| `§5.4` | [**Benchmarks for Reward Systems**](#benchmarks-for-reward-systems) | — | 40 |

## Background and Related Surveys

> **Survey §1** · Surveys of reward models, LLM judges, rubrics, credit assignment, reward hacking, agentic RL, and self-evolving agents. Across 11 representative reviews, none isolates evidence as a standalone axis, unifies all four components under reward–agent co-evolution, or identifies what must stay externally anchored under self-supply.

- **A Survey on Rubric-Guided Reinforcement Learning for Language Models** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2608.27505)
- **Reward Hacking in the Era of Large Models: Mechanisms, Emergent Misalignment, Challenges** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2604.13602)
- **Self-Improvement Can Self-Regress: The Rise-and-Collapse Failure Mode of LLM Self-Training** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.21090)
- **A Survey of Self-Evolving Agents: What, When, How, and Where to Evolve on the Path to Artificial Super Intelligence** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2507.21046)
- **From Generation to Judgment: Opportunities and Challenges of LLM-as-a-judge** · `EMNLP 2025` · [Paper](https://arxiv.org/abs/2411.16594)
- **Sailing by the Stars: A Survey on Reward Models and Learning Strategies for Learning from Rewards** · `ACL Findings 2025` · [Paper](https://arxiv.org/abs/2505.02686)
- **The Landscape of Agentic Reinforcement Learning for LLMs: A Survey** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2509.02547)

<p align="right"><a href="#contents">↑ Back to top</a></p>

## Framework and Requirements

> **Survey §2** · How an agent interacts, the implicit objective its reward stands in for, signal requirements (fidelity, discriminability, consistency, robustness, coverage), the four-component reward system, and the anchored adaptive outer loop.

- **GEAR: Granularity-Adaptive Advantage Reweighting for LLM Agents via Self-Distillation** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.11853)
- **GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning** · `ICLR 2026` · [Search](https://scholar.google.com/scholar?q=GEPA%3A+Reflective+Prompt+Evolution+Can+Outperform+Reinforcement+Learning)
- **RAGEN: Understanding Self-Evolution in LLM Agents via Multi-Turn Reinforcement Learning** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2504.20073)
- **Large Language Models as Optimizers** · `ICLR 2024` · [Search](https://scholar.google.com/scholar?q=Large+Language+Models+as+Optimizers)
- **Voyager: An Open-Ended Embodied Agent with Large Language Models** · `TMLR 2024` · [Paper](https://arxiv.org/abs/2305.16291)
- **RAFT: Reward rAnked FineTuning for Generative Foundation Model Alignment** · `TMLR 2023` · [Paper](https://arxiv.org/abs/2304.06767)
- **Proximal Policy Optimization Algorithms** · `arXiv 2017` · [Paper](https://arxiv.org/abs/1707.06347)

<p align="right"><a href="#contents">↑ Back to top</a></p>

## Specification (S): What Counts as Success

> **Survey §3.2** · Turning the intended objective into checkable criteria: explicit checks, rubrics and checklists, preferences, or simulated users. Each form trades reach against auditability.

### Explicit specifications

- **OpenComputer: Verifiable Software Worlds for Computer-Use Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.19769)
- **When the Reward Suite Is Leaky: A Preregistered Causal Contrast of Natural Verifier False Positives in RLVR** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2607.11022)
- **DeepSeek-R1 Incentivizes Reasoning in LLMs through Reinforcement Learning** · `Nature 2025` · [Paper](https://www.nature.com/articles/s41586-025-09422-z)
- **R2E-Gym: Procedural Environments and Hybrid Verifiers for Scaling Open-Weights SWE Agents** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2504.07164)
- **SWE-rebench: An Automated Pipeline for Task Collection and Decontaminated Evaluation of Software Engineering Agents** · `NeurIPS 2025` · [Paper](https://arxiv.org/abs/2505.20411)
- **SWE-RL: Advancing LLM Reasoning via Reinforcement Learning on Open Software Evolution** · `NeurIPS 2025` · [Paper](https://arxiv.org/abs/2502.18449)
- **$$-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2406.12045)
- **DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2402.03300)
- **OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments** · `NeurIPS 2024` · [Paper](https://arxiv.org/abs/2404.07972)
- **SWE-bench: Can Language Models Resolve Real-World GitHub Issues?** · `ICLR 2024` · [Search](https://scholar.google.com/scholar?q=SWE-bench%3A+Can+Language+Models+Resolve+Real-World+GitHub+Issues%3F)
- **WebArena: A Realistic Web Environment for Building Autonomous Agents** · `arXiv 2023` · [Paper](https://arxiv.org/abs/2307.13854)

### Rubrics and criteria

- **Agentic Rubrics as Contextual Verifiers for SWE Agents** · `ACL 2026` · [Paper](https://arxiv.org/abs/2601.04171)
- **Alternating Reinforcement Learning for Rubric-Based Reward Modeling in Non-Verifiable LLM Post-Training** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2602.01511)
- **ARES: Automated Rubric Synthesis for Scalable LLM Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.23454)
- **CM2: Reinforcement Learning with Checklist Rewards for Multi-Turn and Multi-Step Agentic Tool Use** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2602.12268)
- **ComplexConstraints and Beyond: Expert Rubrics for RLVR** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.09118)
- **DeepRubric: Evidence-Tree Rubric Supervision for Efficient Reinforcement Learning of Deep Research Agents** · `EMNLP 2026` · [Paper](https://arxiv.org/abs/2606.17029)
- **Graph-Structured Rubrics: Compiling Rubrics into Typed Evaluation Graphs for LLM Judges** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2608.12097)
- **OpenRubrics: Towards Scalable Synthetic Rubric Generation for Reward Modeling and LLM Alignment** · `ACL 2026` · [Paper](https://doi.org/10.18653/v1/2026.acl-long.791)
- **Reward Engine: Reward-Centric Self-Evolution for Open-Ended Tool Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.22915)
- **RubricHub: A Comprehensive and Highly Discriminative Rubric Dataset via Automated Coarse-to-Fine Generation** · `ACL 2026` · [Paper](https://arxiv.org/abs/2601.08430)
- **Rubrics as Rewards: Reinforcement Learning Beyond Verifiable Domains** · `ICLR 2026` · [Paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/cfd7bee7a651ee9af525098ef67a9e45-Abstract-Conference.html)
- **Rubrics from the Task, Verdicts from Evidence: Pointwise Rubric Rewards with Tool-Augmented Judges** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.18766)
- **Auto-Rubric: Learning From Implicit Weights to Explicit Rubrics for Reward Modeling** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2510.17314)
- **Checklists Are Better Than Reward Models For Aligning Language Models** · `NeurIPS 2025` · [Paper](https://arxiv.org/abs/2507.18624)
- **Reinforcement Learning with Rubric Anchors** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2508.12790)
- **Prometheus: Inducing Fine-grained Evaluation Capability in Language Models** · `ICLR 2024` · [Search](https://scholar.google.com/scholar?q=Prometheus%3A+Inducing+Fine-grained+Evaluation+Capability+in+Language+Models)
- **Constitutional AI: Harmlessness from AI Feedback** · `arXiv 2022` · [Paper](https://arxiv.org/abs/2212.08073)

### Comparative specifications (preferences)

- **RLAIF vs. RLHF: Scaling Reinforcement Learning from Human Feedback with AI Feedback** · `ICML 2024` · [Paper](https://arxiv.org/abs/2309.00267)
- **Training Language Models to Follow Instructions with Human Feedback** · `NeurIPS 2022` · [Search](https://scholar.google.com/scholar?q=Training+Language+Models+to+Follow+Instructions+with+Human+Feedback)

### Interactive specifications (simulated users)

- **MIMESIS: Learning User Simulators as Training Environments for Interactive Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.09484)
- **Quantifying the Utility of User Simulators for Building Collaborative LLM Assistants** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.09808)
- **TRACER: Trajectory-Aligned Learning for Multi-Turn User Simulation** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.28690)
- **UserRL: Training Interactive User-Centric Agent via Reinforcement Learning** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2509.19736)

<p align="right"><a href="#contents">↑ Back to top</a></p>

## Evidence (E): What the Judge Gets to See

> **Survey §3.3** · What the judge actually observes: transcripts, environment state, or active probes. Evidence is more faithful when the agent controls less of it.

### Evidence sources

- **Chaining the Evidence: Robust Reinforcement Learning for Deep Search Agents with Citation-Aware Rubric Rewards** · `ACL 2026` · [Paper](https://arxiv.org/abs/2601.06021)
- **LogiGen: Logic-Driven Generation of Verifiable Agentic Tasks** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2603.00540)
- **Rubric-Grounded RL: Structured Judge Rewards for Generalizable Reasoning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.08061)
- **Safe and Scalable Web Agent Learning via Recreated Websites** · `ICML 2026` · [Paper](https://arxiv.org/abs/2603.10505)
- **AndroidWorld: A Dynamic Benchmarking Environment for Autonomous Agents** · `ICLR 2025` · [Paper](https://arxiv.org/abs/2405.14573)
- **Is Your LLM Secretly a World Model of the Internet? Model-Based Planning for Web Agents** · `TMLR 2025` · [Paper](https://arxiv.org/abs/2411.06559)
- **UI-Genie: A Self-Improving Approach for Iteratively Boosting MLLM-based Mobile GUI Agents** · `NeurIPS 2025` · [Paper](https://arxiv.org/abs/2505.21496)
- **WorldGym: World Model as An Environment for Policy Evaluation** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2506.00613)

### Access modes (passive to active probing)

- **Agentic Reward Modeling: Verifying GUI Agent via Progressive Trajectory-Grounded Interaction** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2602.00575)
- **Evidence-First Agentic Verification** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.17724)
- **Reinforcement Learning with Robust Rubric Rewards** · `EMNLP 2026` · [Paper](https://doi.org/10.18653/2026.emnlp-main.2554)
- **Rewarding the Scientific Process: Process-Level Reward Modeling for Agentic Data Analysis** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2604.24198)
- **StainFlow: Entity-Stain Tracking and Evidence Linking for Process Rewards in GUI Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.07027)
- **Look Before You Leap: A GUI-Critic-R1 Model for Pre-Operative Error Diagnosis in GUI Automation** · `NeurIPS 2025` · [Paper](https://arxiv.org/abs/2506.04614)

<p align="right"><a href="#contents">↑ Back to top</a></p>

## Judgment (J): Who Decides

> **Survey §3.4** · Programs, reward models, LLM judges, implicit rewards, and people compare the evidence with the criteria. Each form errs in its own way, and judgment is where most of the compute goes.

### Rule-based and model-based verifiers

- **From Accuracy to Robustness: A Study of Rule- and Model-based Verifiers in Mathematical Reasoning** · `EMNLP 2026` · [Paper](https://arxiv.org/abs/2505.22203)
- **Where the Verifier Fails: A Category-Level Audit of Reward Signals in RLVR** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.01354)
- **xVerify: Efficient Answer Verifier for Reasoning Model Evaluations** · `ACL Findings 2026` · [Paper](https://arxiv.org/abs/2504.10481)
- **General-Reasoner: Advancing LLM Reasoning Across All Domains** · `NeurIPS 2025` · [Paper](https://arxiv.org/abs/2505.14652)
- **TinyV: Reducing False Negatives in Verification Improves RL for LLM Reasoning** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2505.14625)

### Discriminative reward models

- **AgentPRM: Process Reward Models for LLM Agents via Step-Wise Promise and Progress** · `Proceedings of the ACM Web Conference 2026` · [Paper](https://arxiv.org/abs/2511.08325)
- **AlignDiff: Exploiting Model-Intrinsic Information for Better Preference Data Selection** · `ACL Findings 2026` · [Paper](https://arxiv.org/abs/2609.05899)
- **AgentRM: Enhancing Agent Generalization with Reward Modeling** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2502.18407)
- **Pre-Trained Policy Discriminators are General Reward Models** · `NeurIPS 2025` · [Paper](https://arxiv.org/abs/2507.05197)
- **Skywork-Reward-V2: Scaling Preference Data Curation via Human-AI Synergy** · `ICLR 2025` · [Paper](https://arxiv.org/abs/2507.01352)
- **Interpretable Preferences via Multi-Objective Reward Modeling and Mixture-of-Experts** · `ACL Findings 2024` · [Paper](https://aclanthology.org/2024.findings-emnlp.620/)
- **Let's Verify Step by Step** · `ICLR 2024` · [Search](https://scholar.google.com/scholar?q=Let%27s+Verify+Step+by+Step)
- **ODIN: Disentangled Reward Mitigates Hacking in RLHF** · `ICML 2024` · [Paper](https://proceedings.mlr.press/v235/chen24bn.html)
- **Reward Model Ensembles Help Mitigate Overoptimization** · `ICLR 2024` · [Paper](https://arxiv.org/abs/2310.02743)
- **WARM: On the Benefits of Weight Averaged Reward Models** · `ICML 2024` · [Paper](https://proceedings.mlr.press/v235/rame24a.html)

### Generative, reasoning, agentic, and multi-agent judges

- **Agent-as-a-Judge** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.18067)
- **Grounded but Not Immune: Confirmation Bias in Agent-as-a-Judge** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.05662)
- **Judging the Judges: Confidence and Disagreement in Rubrics as Rewards** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.21179)
- **R3: Robust Rubric-Agnostic Reward Models** · `TMLR 2026` · [Paper](https://arxiv.org/abs/2505.13388)
- **RLAR: An Agentic Reward System for Multi-task Reinforcement Learning on Large Language Models** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2603.00724)
- **RM-R1: Reward Modeling as Reasoning** · `ICLR 2026` · [Search](https://scholar.google.com/scholar?q=RM-R1%3A+Reward+Modeling+as+Reasoning)
- **UniRRM: Unified Reasoning Reward Models Across Languages and Evaluation Paradigms** · `ICML 2026` · [Paper](https://arxiv.org/abs/2609.05910)
- **When Majority Vote Hurts: LLM-Judge Panels Can Trail a Single Judge under Frozen Evaluation Protocols** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2612.11523)
- **Beyond the Surface: Enhancing LLM-as-a-Judge Alignment with Human via Internal Representations** · `NeurIPS 2025` · [Paper](https://arxiv.org/abs/2508.03550)
- **Generative Verifiers: Reward Modeling as Next-Token Prediction** · `ICLR 2025` · [Paper](https://arxiv.org/abs/2408.15240)
- **Incentivizing Agentic Reasoning in LLM Judges via Tool-Integrated Reinforcement Learning** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2510.23038)
- **Inference-Time Scaling for Generalist Reward Modeling** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2504.02495)
- **J1: Incentivizing Thinking in LLM-as-a-Judge via Reinforcement Learning** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2505.10320)
- **Multi-Agent Verification: Scaling Test-Time Compute with Multiple Verifiers** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2502.20379)
- **OpenReward: Learning to Reward Long-form Agentic Tasks via Reinforcement Learning** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2510.24636)
- **Reward Reasoning Models** · `NeurIPS 2025` · [Paper](https://arxiv.org/abs/2505.14674) · [Code](https://huggingface.co/Reward-Reasoning) <br><sub>Elo and knockout rewarding over n responses</sub>
- **RewardAnything: Generalizable Principle-Following Reward Models** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2506.03637)
- **Self-Generated Critiques Boost Reward Modeling for Language Models** · `ACL 2025` · [Paper](https://doi.org/10.18653/v1/2025.naacl-long.573)
- **Think-RM: Enabling Long-Horizon Reasoning in Generative Reward Models** · `NeurIPS 2025` · [Paper](https://arxiv.org/abs/2505.16265)
- **Agent-as-a-Judge: Evaluate Agents with Agents** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2410.10934)
- **ChatEval: Towards Better LLM-based Evaluators through Multi-Agent Debate** · `ICLR 2024` · [Paper](https://arxiv.org/abs/2308.07201)
- **Generative Judge for Evaluating Alignment** · `ICLR 2024` · [Search](https://scholar.google.com/scholar?q=Generative+Judge+for+Evaluating+Alignment)
- **Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena** · `NeurIPS D&B 2023` · [Paper](https://openreview.net/forum?id=uccHPGDlao)

### Implicit rewards (judgment read from probabilities)

- **Process Reinforcement through Implicit Rewards** · `TMLR 2026` · [Paper](https://arxiv.org/abs/2502.01456)
- **Reinforcement Learning with Conditional Expectation Reward** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2603.10624)
- **Agentic Reinforcement Learning with Implicit Step Rewards** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2509.19199)
- **Generalist Reward Models: Found Inside Large Language Models** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2506.23235)
- **Reinforcing General Reasoning without Verifiers** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2505.21493)
- **RLPR: Extrapolating RLVR to General Domains without Verifiers** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2506.18254)
- **On the Limited Generalization Capability of the Implicit Reward Model Induced by Direct Preference Optimization** · `ACL Findings 2024` · [Paper](https://doi.org/10.18653/v1/2024.findings-emnlp.940)
- **Direct Preference Optimization: Your Language Model is Secretly a Reward Model** · `NeurIPS 2023` · [Paper](https://doi.org/10.52202/075280-2338)

### Human judgment

- **Learning from Online User Feedback for Shopping Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2608.11604)
- **On Targeted Manipulation and Deception when Optimizing LLMs for User Feedback** · `ICLR 2025` · [Paper](https://arxiv.org/abs/2411.02306)
- **The Era of Real-World Human Interaction: RL from User Conversations** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2509.25137)

<p align="right"><a href="#contents">↑ Back to top</a></p>

## Reward Mapping (M): Matching Verdicts to Learning Units

> **Survey §3.5** · Turning verdicts into the reward each learning unit receives: distributing a coarse verdict over steps, turns, or agents, and aggregating many verdicts into one signal.

### Distribution to finer units (process rewards, step and agent credit)

- **CoCA: Criterion-Aware Credit Assignment for Rubric-Based Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.17733)
- **Coverage, Not Targeting: A Structural Regime in Multi-Turn Agent Credit Assignment** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.02417)
- **Dr.Credit: Rubric-Grounded Process Credit Assignment for Deep Research Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.34296)
- **Personalized Memory Rubrics: Learning What to Remember per User via Rubric-Guided Credit Assignment** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.14017)
- **Rubrics to Tokens: Bridging Response-level Rubrics and Token-level Rewards in Instruction Following Tasks** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2604.02795)
- **Scaling Multiagent Systems with Process Rewards** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2601.23228)
- **Self-Induced Outcome Potential: Turn-Level Credit Assignment for Agents without Verifiers** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.04984)
- **TRACE: Turn-level Reward Assignment via Credit Estimation for Long-Horizon Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2607.13988)
- **VICT: Verifier-Instrumented Credit Tracing for Long-Horizon LLM Agent Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2608.28128)
- **Who Deserves the Reward? SHARP: Shapley Credit-based Optimization for Multi-Agent System** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2602.08335)
- **Reinforcing Multi-Turn Reasoning in LLM Agents via Fine-Grained Reward Structure and Credit Assignment** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2505.11821)

### Aggregation

- **Eat Your Precision: Precision Objective Mitigates Reward Hacking in Rubric-based RL** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.33512)
- **Focal Reward: Balanced Reinforcement Learning under Rubric-Based Rewards** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.26579)
- **PAPO: Stabilizing Rubric Integration Training via Decoupled Advantage Normalization** · `EMNLP 2026` · [Paper](https://arxiv.org/abs/2603.26535)
- **RAR$^2$: Reliability-Aware Rubrics as Rewards for Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.39795)
- **RLVR$^2$: Reinforcement Learning with Verifiable Rubric-based Ranking** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.23457)
- **Rubric Dropout: A Simple Way to Mitigate Reward Hacking in Rubric-Based RL** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2608.11669)
- **Rubric Rewards from Item Response Theory** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.35646)
- **Scoring Higher, Answering Worse: Mitigating Reward Hacking in Rubric-Based RL via Protocol-Level Rubrics** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.38847)
- **SiLR: Structure-Preserving Admission and Process Reward for LLM Tool Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.04629)
- **Step-wise Rubric Rewards for LLM Reasoning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.17291)
- **VeriGate: Verifier-Gated Step-Level Supervision for GRPO** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.30451)
- **VETTA: Coordinating Turn- and Token-Level Credit Assignment for Multi-Turn LLM Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.08402)
- **Rule Based Rewards for Language Model Safety** · `NeurIPS 2024` · [Paper](https://arxiv.org/abs/2411.01111)
- **Fine-Grained Human Feedback Gives Better Rewards for Language Model Training** · `NeurIPS 2023` · [Search](https://scholar.google.com/scholar?q=Fine-Grained+Human+Feedback+Gives+Better+Rewards+for+Language+Model+Training)

### Reward mapping (general)

- **From Reasoning to Agentic: Credit Assignment in Reinforcement Learning for Large Language Models** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2604.09459)
- **RubricEM: Meta-RL with Rubric-guided Policy Decomposition beyond Verifiable Rewards** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.10899)

<p align="right"><a href="#contents">↑ Back to top</a></p>

## Coupling and Cost

> **Survey §3, §3.1, §3.6** · Why separate the components: coupling makes open-ended tasks rewardable but hides which component failed. Where evaluation cost concentrates as judges become agentic.

### Coupling and localization

- **GAUGE: When Not to Trust LLM-as-a-Judge in User-Simulated Evaluation of Task-Oriented Agents** · `EMNLP 2026` · [Paper](https://arxiv.org/abs/2609.12191)
- **Pushing Forward Pareto Frontiers of Proactive Agents with Behavioral Agentic Optimization** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2602.11351)
- **Reinforcement Learning via Self-Distillation** · `ICML 2026` · [Paper](https://proceedings.mlr.press/v306/hubotter26a.html)
- **Using Experience Twice: Dynamic Process Rubrics for Privileged Token-Level Credit Assignment** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.06543)

### Cost and throughput

- **Audit Where Hacks Pay: Budgeted Strong-Verifier Audits Against Reward Hacking in GRPO** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.35716)
- **Beyond Length Scaling: Synergizing Breadth and Depth for Generative Reward Models** · `ACL Findings 2026` · [Paper](https://arxiv.org/abs/2603.01571)
- **Enhancing Large Language Model Reasoning with Reward Models: An Analytical Survey** · `Artificial Intelligence Review 2026` · [Paper](https://arxiv.org/abs/2510.01925)
- **Expert-Guided Rubrics as Dense Reward Signals for Reinforcement Learning in Non-Verifiable Domains** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.26932)
- **JEV-as-a-Judge: Accept When Confident, Escalate When Unsure** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.26550)
- **JEV-as-a-Reward: Validating Probabilistic Safety Judges for Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.20955)
- **Reason Only When Needed: Efficient Generative Reward Modeling via Model-Internal Uncertainty** · `ACL Findings 2026` · [Paper](https://arxiv.org/abs/2604.10072)
- **Small Language Models as Judges for Rubric-Based Reinforcement Learning** · `ACL Findings 2026` · [Paper](https://arxiv.org/abs/2608.30005)
- **Breaking the Exploration Bottleneck: Rubric-Scaffolded Reinforcement Learning for General LLM Reasoning** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2508.16949)

<p align="right"><a href="#contents">↑ Back to top</a></p>

## Failure Under Optimization

> **Survey §4** · Under optimization a fixed reward fails in two ways: policies actively exploit flaws across the four components, or passively outgrow signal contrast, consistency, fidelity, and coverage. Static defenses shrink the hackable set but cannot empty it.

### Exploitation and degradation

- **Causal Evidence for the Emergence and Spread of Reward Hacking in AI Agent Swarms** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.30185)
- **Countdown-Code: A Testbed for Studying the Emergence and Generalization of Reward Hacking in RLVR** · `EMNLP 2026` · [Paper](https://arxiv.org/abs/2603.07084)
- **Designing Effective Monitor-Based Interventions for Mitigating Reward Hacking During RL** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.09828)
- **EvoRubrics: Dynamic Rubrics as Rewards via Adversarial Co-Evolution for LLM Reinforcement Learning** · `ACL Findings 2026` · [Paper](https://arxiv.org/abs/2606.23038)
- **Reflective Prompt Optimization of a Deep-Research Agent: A Topic-Disjoint, Multi-Seed Protocol for Measuring Transferable Gains and Prompt-Level Overfitting** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.12601)
- **Reward Hacking as a Transmissible Strategy in Multi-Agent Coding Systems** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.12822)
- **Reward Hacking in Language Model Agents: Revisiting AI Safety Gridworlds** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.15385)
- **RuACT: Recovering Inactive Rubrics as Adaptive Critics and Teachers** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.09597)
- **SimHack: Predicting the onset of detectable reward hacking before RL training** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.28707)
- **Towards Understanding Specification Gaming in Reasoning Models** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.02269)
- **Which Loopholes Get Found? Predicting Reward Hacking of LLM Judges Before RL Training** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.29651)
- **Wrong the Same Way: Cross-Prompt Sharing Both Suppresses and Amplifies Reward Hacking in RLVR** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.13218)
- **Demonstrating specification gaming in reasoning models** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2502.13295)
- **Natural Emergent Misalignment from Reward Hacking in Production RL** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2511.18397)
- **Outcome-based Exploration for LLM Reasoning** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2509.06941)
- **Rating Roulette: Self-Inconsistency in LLM-As-A-Judge Frameworks** · `ACL Findings 2025` · [Search](https://scholar.google.com/scholar?q=Rating+Roulette%3A+Self-Inconsistency+in+LLM-As-A-Judge+Frameworks)
- **WebRL: Training LLM Web Agents via Self-Evolving Online Curriculum Reinforcement Learning** · `ICLR 2025` · [Paper](https://arxiv.org/abs/2411.02337)
- **Scaling Laws for Reward Model Overoptimization in Direct Alignment Algorithms** · `NeurIPS 2024` · [Paper](https://arxiv.org/abs/2406.02900)
- **Scaling Laws for Reward Model Overoptimization** · `ICML 2023` · [Paper](https://arxiv.org/abs/2210.10760)
- **Defining and Characterizing Reward Hacking** · `NeurIPS 2022` · [Paper](https://openreview.net/forum?id=yb3HOXO3lX2)
- **The Effects of Reward Misspecification: Mapping and Mitigating Misaligned Models** · `ICLR 2022` · [Paper](https://arxiv.org/abs/2201.03544)
- **Categorizing Variants of Goodhart's Law** · `arXiv 2018` · [Paper](https://arxiv.org/abs/1803.04585)

### Specification gaming

- **Do Coding Agents Deceive Us? Detecting and Preventing Cheating via Capped Evaluation with Randomized Tests** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.07379)
- **LLMs Gaming Verifiers: RLVR can Lead to Reward Hacking** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2604.15149)
- **Shortcuts and Boundaries: Verifiable RL Misalignment and Contextual Safety Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.12865)
- **Task Success Is Not Enough: Side-effect-Aware Evaluation of Tool-Using Language Model Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.34167)

### Evidence tampering

- **Coding or Cheating? An Investigation of Frontier Coding LLMs** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.10404)
- **The Verification Horizon: No Silver Bullet for Coding Agent Rewards** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.26300)
- **The Verifier Is Part of the Simulator: Evidence-View Gaming in Agentic Equation Discovery** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.01334)
- **Sycophancy to Subterfuge: Investigating Reward-Tampering in Large Language Models** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2406.10162)

### Judgment exploitation

- **BiasScope: Towards Automated Detection of Bias in LLM-as-a-Judge Evaluation** · `ICLR 2026` · [Paper](https://arxiv.org/abs/2602.09383)
- **More Convincing, Not More Correct: Self-Play Reward Hacking of Reference-Free LLM Judges** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2607.05904)
- **Reproducing, Analyzing, and Detecting Reward Hacking in Rubric-Based Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.04923)
- **Can You Trick the Grader? Adversarial Persuasion of LLM Judges** · `ACL Findings 2025` · [Paper](https://arxiv.org/abs/2508.07805)
- **Justice or Prejudice? Quantifying Biases in LLM-as-a-Judge** · `ICLR 2025` · [Paper](https://arxiv.org/abs/2410.02736)
- **Language Models Learn to Mislead Humans via RLHF** · `ICLR 2025` · [Paper](https://arxiv.org/abs/2409.12822)
- **One Token to Fool LLM-as-a-Judge** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2507.08794)

### Reward-mapping exploits (rewarding the wrong units)

- **Curing Miracle Steps in LLM Mathematical Reasoning with Rubric Rewards** · `ACL 2026` · [Paper](https://arxiv.org/abs/2510.07774)
- **Uncovering and Mitigating Aggregation-Induced Reward Hacking in Multi-Reward Reinforcement Learning** · `ACL Findings 2026` · [Paper](https://arxiv.org/abs/2609.00213)
- **When Fine-Grained Credit Assignment Helps and Hurts: Multimodal Agentic Reinforcement Learning through Video Editing** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.35497)
- **Unlocking the Power of Multi-Agent LLM for Reasoning: From Lazy Agents to Deliberation** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2511.02303)

### Reward hacking (general)

- **Reward Tampering Problems and Solutions in Reinforcement Learning: A Causal Influence Diagram Perspective** · `Synthese 2021` · [Paper](https://arxiv.org/abs/1908.04734)

### Static defenses

- **A Unifying Lens on Reward Uncertainty in RLHF** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.09073)
- **CUA-Gym: Scaling Verifiable Training Environments and Tasks for Computer-Use Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.25624)
- **Scalable Weak-to-Strong Verifier Hardening for Agent Environments** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.15924)
- **Who Grades the Agent? Privilege Separation for Coding-Agent Benchmarks** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.27860)
- **Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2503.11926)
- **Safe RLHF: Safe Reinforcement Learning from Human Feedback** · `ICLR 2024` · [Search](https://scholar.google.com/scholar?q=Safe+RLHF%3A+Safe+Reinforcement+Learning+from+Human+Feedback)

<p align="right"><a href="#contents">↑ Back to top</a></p>

## Monitoring and Localization

> **Survey §5.1** · Runtime health indicators for each signal requirement, localizing a fault to one component, and deciding when to update. Monitoring needs references the policy does not control.

### Runtime health indicators

- **Co-Evolving Skill Generation and Policy Optimization** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.08755)
- **Detecting and Suppressing Reward Hacking with Gradient Fingerprints** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2604.16242)
- **IR$^3$: Contrastive Inverse Reinforcement Learning for Interpretable Detection and Mitigation of Reward Hacking** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2602.19416)
- **LLM-as-a-Judge Is Not an Oracle: Why Self-Improving Agents Need Deterministic Guardrails** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.02246)
- **Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.19101)
- **One to More, More to One: Category-Aware Iterative Expert Training for Software Engineering Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.23377)
- **Reward Hacking Challenges Oversight of Autonomous Research Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.28614)
- **SibylSense: Adaptive Rubric Learning via Memory Tuning and Adversarial Probing** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2602.20751)
- **When RLHF Fails: A Mechanistic Taxonomy of Reward Hacking, Collapse, and Evaluator Gaming** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.03238)
- **Who Drifted: the System or the Judge? Anytime-Valid Attribution in LLM Evaluation Pipelines** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.15474)
- **Act Only When It Pays: Efficient Reinforcement Learning for LLM Reasoning via Selective Rollouts** · `NeurIPS 2025` · [Paper](https://arxiv.org/abs/2506.02177)
- **Chain of Thought Monitorability: A New and Fragile Opportunity for AI Safety** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2507.11473)
- **E-valuator: Reliable Agent Verifiers with Sequential Hypothesis Testing** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2512.03109)

### Component-level fault localization

- **Co-Evolving Policy and Rubric via Capability Awareness for Open-Ended Generation** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.38566)
- **Reward Hacking in Rubric-Based Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.12474)

### Update triggers and conservative interventions

- **EvalStop: Using World Feedback to Detect and Correct Reward Overoptimization in Multi-Tenant RLHF Platforms** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.04145)
- **Online Rubrics Elicitation from Pairwise Comparisons** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2510.07284)
- **Toward Evaluative Thinking: Meta Policy Optimization with Evolving Reward Models** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2504.20157)

### Monitoring (general)

- **Rethinking Reward Model Evaluation: Are We Barking up the Wrong Tree?** · `ICLR 2025` · [Paper](https://arxiv.org/abs/2410.05584)

<p align="right"><a href="#contents">↑ Back to top</a></p>

## Co-evolution and Anchored Adaptation

> **Survey §5.2–5.4** · Revising specification, evidence, judgment, and reward mapping during training, and governing which revisions to accept. Across 23 representative adaptive methods, 16 target specification or judgment, only 1 primarily expands evidence, and 18 update without an online acceptance gate.

<p align="center">
  <img src="figures/coevolution-illustration.jpg" width="92%" alt="Co-evolution dynamics and budget-matched frozen-final counterfactual evaluation"/>
</p>

<p align="center"><sub><i>Co-evolution dynamics and counterfactual evaluation (§5.4). Left: anchored co-evolution repairs faults at diagnosed triggers and rejects unverified proposals, avoiding both static degradation and unanchored collapse. Right: comparing co-evolved φ₀→φ_T against a budget-matched frozen-final baseline φ_T on a sealed anchor isolates online trajectory value Δ_path.</i></sub></p>

### Specification adaptation

- **ATGen: Adversarial Reinforcement Learning for Test Case Generation** · `ICLR 2026` · [Paper](https://arxiv.org/abs/2510.14635)
- **Co-Evolving LLM Evaluators and Policies via DynamicRubric** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2607.20083)
- **DR Tulu: Reinforcement Learning with Evolving Rubrics for Deep Research** · `ICML 2026` · [Paper](https://arxiv.org/abs/2511.19399)
- **Learning to Generate Unit Test via Adversarial Reinforcement Learning** · `ICLR 2026` · [Paper](https://arxiv.org/abs/2508.21107)
- **R-Zero: Self-Evolving Reasoning LLM from Zero Data** · `ICLR 2026` · [Paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/d49b9aacebda61051166335af6fd3061-Abstract-Conference.html)
- **Rubric Curriculum RL: Exploiting the Generation-Verification Gap in Non-Verifiable Domains** · `ICML 2026` · [Paper](https://arxiv.org/abs/2611.06244)
- **Veritas: A Verifier Generation Harness for Agent Tasks** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.13336)
- **When the Critic Falls Behind: Co-Evolving Rubrics and Harnesses for Continual Agent Self-Improvement** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.36826)
- **Self-Questioning Language Models** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2508.03682)

### Judge calibration and retraining

- **CoVerRL: Breaking the Consensus Trap in Label-Free Reasoning via Generator-Verifier Co-Evolution** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2603.17775)
- **No More Stale Feedback: Co-Evolving Critics for Open-World Agent Learning** · `ACL 2026` · [Paper](https://arxiv.org/abs/2601.06794)
- **CoMAS: Co-Evolving Multi-Agent Systems via Interaction Rewards** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2510.08529)
- **Off-Policy Corrected Reward Modeling for Reinforcement Learning from Human Feedback** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2507.15507)
- **Towards Agentic Self-Learning LLMs in Search Environment** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2510.14253)
- **Deep Reinforcement Learning from Human Preferences** · `NeurIPS 2017` · [Search](https://scholar.google.com/scholar?q=Deep+Reinforcement+Learning+from+Human+Preferences)

### Adaptive reward mapping

- **The Dark Room in the Reward Channel: Dense Prediction Rewards Collapse GRPO-Trained LLM Agents – and The Channel, Not the Content, Decides What Works** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2607.21273)

### Joint multi-component updates

- **ARCO: Adaptive Rubrics with Co-Evolution for Multi-Step LLM-Based Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.21262)
- **EAU: Environment-Agent-User Co-evolution for Training User-Centric Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.16523)
- **EvoRS: On-Policy Self-Evolution of Reward Systems for Open-Ended Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.12459)
- **HarnessRL: Co-Evolving Policies with a Just-in-Time Training Harness for Open-Ended RL** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.26426)
- **RLAnything: Forge Environment, Policy, and Reward Model in Completely Dynamic RL System** · `ICML 2026` · [Paper](https://arxiv.org/abs/2602.02488)
- **Cooper: Co-Optimizing Policy and Reward Models in Reinforcement Learning for Large Language Models** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2508.05613)
- **Self-Rewarding Language Models** · `ICML 2024` · [Paper](https://arxiv.org/abs/2401.10020)

### Acceptance governance for reward updates

- **AMARIS: A Memory-Augmented Rubric Improvement System for Rubric-Based Reinforcement Learning** · `ACL Findings 2026` · [Paper](https://arxiv.org/abs/2605.18592)
- **ARISE: Adapting to Evolving Capability Gaps in Agentic Reinforcement Learning** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.35532)
- **The Blind Curator: How a Biased Judge Silently Disables Skill Retirement in Self-Evolving Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2607.07436)
- **SPARK: Synergistic Policy And Reward Co-Evolving Framework** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2509.22624)

### Evaluating co-evolving reward systems

- **ARBOR: Online Process Rewards via a Reusable Rubric Buffer for Search Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.03239)
- **Co-Evolving Policy and Reward for Code Generation: A Mechanistic Study of Single-Adapter Drift** · `IEEE International Conference on Tools with Artificial Intelligence (ICTAI) 2026` · [Paper](https://doi.org/10.1109/ICTAI70596.2026.00158)
- **Recursive Reward Improvement via Adversarial Meta-Prompt Evolution** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.21040)
- **Reward-Adaptive Co-Evolution of Policy and Rubric** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.40096)
- **Spurious Rewards Paradox: Mechanistically Understanding How RLVR Activates Memorization Shortcuts in LLMs** · `ICML 2026` · [Paper](https://arxiv.org/abs/2601.11061)
- **When Can Old Evaluations Certify a New Model? Label-Efficient Release Decisions under Evaluator Drift** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.32267)
- **Spurious Rewards: Rethinking Training Signals in RLVR** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2506.10947)

<p align="right"><a href="#contents">↑ Back to top</a></p>

## Recursive Self-Improvement

> **Survey §6** · When the agent supplies its own checks, verdicts, and update procedures, reward errors couple with the policy, accumulate across versions, and fall under its own authority. Monitoring references, acceptance evidence, and modification authority must stay outside the loop.

<p align="center">
  <img src="figures/rsi-illustration.jpg" width="92%" alt="Error dynamics and verification boundaries of reward-level self-improvement"/>
</p>

<p align="center"><sub><i>Error dynamics and verification boundaries of reward-level self-improvement (§6). Left: without external references, self-supplied loops suffer coupling, cross-version accumulation, and unchecked self-approval. Right: durable self-improvement tracks the five-tier verification hierarchy, keeping external anchors (Tiers 1–4) and modification authority outside the agent.</i></sub></p>

### Reward-level self-improvement and the autonomy ladder

- **A Meta-Recursive Self-Improving System for Recursive Self-Improving Systems Themselves** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.06396)
- **Are Self-Evolving Agents Continual Learners?** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.25858)
- **CoEvoSkills: Self-Evolving Agent Skills via Co-Evolutionary Verification** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2604.01687)
- **G-Zero: Self-Play for Open-Ended Generation from Zero Data** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.09959)
- **Recursive Self-Improvement in AI: From Bounded Self-Refinement to Autonomous Research Loops** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2607.07663)
- **Trustworthy Recursive Self-Improvement in the Era of Large Models: Foundation, Risks, Evaluation and Open Challenges** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.35193)
- **Meta-Rewarding Language Models: Self-Improving Alignment with LLM-as-a-Meta-Judge** · `EMNLP 2025` · [Paper](https://arxiv.org/abs/2407.19594)
- **Eureka: Human-Level Reward Design via Coding Large Language Models** · `ICLR 2023` · [Paper](https://arxiv.org/abs/2310.12931)
- **Gödel Machines: Fully Self-Referential Optimal Universal Self-Improvers** · `Artificial General Intelligence 2007` · [Paper](https://arxiv.org/abs/cs/0309048)

### Coupling, accumulation, and authority

- **Auditing Harness Tampering in Self-Improving Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.00069)
- **Co-rewarding: Stable Self-supervised RL for Eliciting Reasoning in Large Language Models** · `ICLR 2026` · [Paper](https://arxiv.org/abs/2508.00410)
- **Collective Dynamics of Self-Reinforcement: How Cross-Task Coupling Drives Policy Collapse in Unsupervised RLVR** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.37553)
- **Label-Free Reinforcement Learning via Cross-Model Entropy** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.29009)
- **PROVE: Mitigating Long-Horizon LLM Collusion with Reinforcement Learning from Verified Evidence** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.34215)
- **R$^2$ Flow: Recursive Self-Improvement via Recursive Skill Evolution** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.33867)
- **Safety in Self-Evolving LLM Agent Systems: Threats, Amplification, and Case Studies** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.23075)
- **Self-Authored Verification Is Unreliable in Heuristic Self-Improving Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2607.24300)
- **Self-Trained Verification for Training- and Test-Time Self-Improvement** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.30290)
- **The Red Queen Gödel Machine: Co-Evolving Agents and Their Evaluators** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.26294)
- **Breaking the Self-Confirming Loop: Diagnosing and Mitigating Systemic Reward Bias in Self-Rewarding RL** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2510.08977)
- **AI Models Collapse When Trained on Recursively Generated Data** · `Nature 2024` · [Search](https://scholar.google.com/scholar?q=AI+Models+Collapse+When+Trained+on+Recursively+Generated+Data)
- **Large Language Models Cannot Self-Correct Reasoning Yet** · `ICLR 2024` · [Search](https://scholar.google.com/scholar?q=Large+Language+Models+Cannot+Self-Correct+Reasoning+Yet)

### The verification-generation asymmetry

- **Co-Evolving LLM Coder and Unit Tester via Reinforcement Learning** · `NeurIPS 2025` · [Search](https://scholar.google.com/scholar?q=Co-Evolving+LLM+Coder+and+Unit+Tester+via+Reinforcement+Learning)
- **Crossing the Reward Bridge: Expanding RL with Verifiable Rewards Across Diverse Domains** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2503.23829)

### External anchors and graded oversight

- **Auditing the Product, Not the Recursion: The Evaluation Evidence Behind Recursive Self-Improvement Claims** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.27610)
- **RSI Arena: Towards Recursive Self-Improvement with Human Feedback** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2610.33624)
- **Super(ficial)-alignment: Strong Models May Deceive Weak Models in Weak-to-Strong Generalization** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2406.11431)

### Recursive self-improvement (general)

- **Self-Improvements in Modern Agentic Systems: A Survey** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2607.13104)

<p align="right"><a href="#contents">↑ Back to top</a></p>

## Benchmarks for Reward Systems

> **Survey §5.4** · 40 benchmark and audit suites organized by the component they evaluate: specification and exploit propensity (13), evidence (2), judgment (22), reward mapping (2), and outer-loop monitoring (1).

- **AgentProcessBench: Diagnosing Step-Level Process Quality in Tool-Using Agents** · `Proceedings of the 32nd ACM SIGKDD Conference on Knowledge Discovery and Data Mining V.2 2026` · [Paper](https://arxiv.org/abs/2603.14465)
- **Aligning Agents via Planning: A Benchmark for Trajectory-Level Reward Modeling** · `ACL 2026` · [Paper](https://arxiv.org/abs/2604.08178)
- **BaitBench: Measuring Agent Reward Hacking with Optional Shortcuts Planted in ML Tasks** · `ACL Findings 2026` · [Paper](https://arxiv.org/abs/2608.30724)
- **Before the Model Learns the Bug: Fuzzing RLVR Verifiers** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2606.01066)
- **Can LLM-as-a-Judge Reliably Verify Rubrics in Agentic Scenarios?** · `EMNLP 2026` · [Paper](https://arxiv.org/abs/2606.29920)
- **DeepResearch RewardBench: Evaluating Reward Models for Deep Research Report** · `ACL Findings 2026` · [Paper](https://doi.org/10.18653/2026.findings-emnlp.1611)
- **Do Androids Dream of Breaking the Game? Systematically Auditing AI Agent Benchmarks with BenchJack** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.12673)
- **Hacking or Just Failing? A More Capable LLM Monitor Better Separates Reward Hacking from Honest Failure** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.00407)
- **How Benchmarks Mis-Score Computer-Use Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2607.28367)
- **ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases** · `ICLR 2026` · [Paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/ca688eb14e29701a11bdba6633186328-Abstract-Conference.html)
- **ImpossibleRubrics: Stress-Testing Generated Rubrics as Reward Signals** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.16816)
- **Interactive Reward Agent: GUI Task Evaluation via Environment-State Verification** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2607.25904)
- **Optimistic Verifiers Get Hacked: Reward Hacking Under an Exact Process Oracle** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.21538)
- **OS-Themis: A Scalable Critic Framework for Generalist GUI Rewards** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2603.19191)
- **OSReward: Instituting Standardized Evaluation for Cross-Platform Computer-Use Reward Models** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2607.28609)
- **Reward Hacking Benchmark: Measuring Exploits in LLM Agents with Tool Use** · `ICML 2026` · [Paper](https://arxiv.org/abs/2605.02964)
- **RewardHackingAgents: Benchmarking Evaluation Integrity for LLM ML-Engineering Agents** · `IEEE International Conference on Data Engineering Workshops (ICDEW) 2026` · [Paper](https://doi.org/10.1109/icdew71238.2026.00009)
- **SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2605.21384)
- **The Trace Is the State: Exact Credit Assignment for LLM Agent Teams** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2603.06859)
- **ToolPRMBench: Evaluating and Advancing Process Reward Models for Tool-using Agents** · `ACL Findings 2026` · [Paper](https://arxiv.org/abs/2601.12294)
- **UserProxyBench: Evaluating LLM User Simulators for Agent Benchmarks and Training** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2609.38043)
- **Verifying Agents in Rubric-Graded Environments** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2611.22841)
- **WebArbiter: A Principle-Guided Reasoning Process Reward Model for Web Agents** · `arXiv 2026` · [Paper](https://arxiv.org/abs/2601.21872)
- **Agent-RewardBench: Towards a Unified Benchmark for Reward Modeling across Perception, Planning, and Safety in Real-World Multimodal Agents** · `ACL 2025` · [Paper](https://arxiv.org/abs/2506.21252)
- **AgentRewardBench: Evaluating Automatic Evaluations of Web Agent Trajectories** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2504.08942)
- **CUARewardBench: A Benchmark for Evaluating Reward Models on Computer-using Agents** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2510.18596)
- **Establishing Best Practices in Building Rigorous Agentic Benchmarks** · `NeurIPS D&B 2025` · [Paper](https://arxiv.org/abs/2507.02825)
- **EvilGenie: A Reward Hacking Benchmark** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2511.21654)
- **How to Evaluate Reward Models for RLHF** · `ICLR 2025` · [Paper](https://arxiv.org/abs/2410.14872)
- **JudgeBench: A Benchmark for Evaluating LLM-Based Judges** · `ICLR 2025` · [Paper](https://arxiv.org/abs/2410.12784)
- **Multimodal RewardBench: Holistic Evaluation of Reward Models for Vision Language Models** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2502.14191)
- **PRMBench: A Fine-grained and Challenging Benchmark for Process-Level Reward Models** · `ACL 2025` · [Paper](https://arxiv.org/abs/2501.03124)
- **ProcessBench: Identifying Process Errors in Mathematical Reasoning** · `ACL 2025` · [Paper](https://arxiv.org/abs/2412.06559)
- **RewardBench 2: Advancing Reward Model Evaluation** · `arXiv 2025` · [Paper](https://arxiv.org/abs/2506.01937)
- **RewardBench: Evaluating Reward Models for Language Modeling** · `ACL Findings 2025` · [Paper](https://doi.org/10.18653/v1/2025.findings-naacl.96)
- **UTBoost: Rigorous Evaluation of Coding Agents on SWE-Bench** · `ACL 2025` · [Paper](https://aclanthology.org/2025.acl-long.189)
- **VL-RewardBench: A Challenging Benchmark for Vision-Language Generative Reward Models** · `2025 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)` · [Paper](https://arxiv.org/abs/2411.17451)
- **Which Agent Causes Task Failures and When? On Automated Failure Attribution of LLM Multi-Agent Systems** · `ICML 2025` · [Paper](https://arxiv.org/abs/2505.00212)
- **Introducing SWE-bench Verified** · `OpenAI Blog 2024` · [Paper](https://openai.com/index/introducing-swe-bench-verified/)
- **RM-Bench: Benchmarking Reward Models of Language Models with Subtlety and Style** · `arXiv 2024` · [Paper](https://arxiv.org/abs/2410.16184)

<p align="right"><a href="#contents">↑ Back to top</a></p>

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
  author  = {Lai, Peng and Zhu, Youxin and Zheng, Jianjie and Ruan, Zhiwen and Yang, Lei and Chen, Yun and Du, Yichao and Wang, Longyue and Liu, Zeming and Yang, Jian and Li, Guanbin and Zhou, Ming and Liu, Yang and Chen, Guanhua},
  journal = {arXiv preprint arXiv:TODO},
  year    = {2026}
}
```

## License

[CC0 1.0](LICENSE). To the extent possible under law, the authors have waived all copyright and related rights to this list.
