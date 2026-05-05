# VulnBot: Autonomous Penetration Testing for a Multi-Agent Collaborative Framework

<p align="center">
  <a href=''><img src='https://img.shields.io/badge/license-MIT-000000.svg'></a> 
  <a href='https://arxiv.org/abs/2501.13411'><img src='https://img.shields.io/badge/arXiv-2501.13411-<color>.svg'></a> 
</p>

## Table of Contents

- [Overview](#overview)
- [Core Contributions](#core-contributions)
- [Proposed Research Extensions](#proposed-research-extensions)
- [Quick Start](#quick-start)
- [Experiment Reproduction](#experiment-reproduction)
- [Project Structure](#project-structure)
- [Roadmap](#roadmap)
- [Citation](#citation)
- [Paper Submission Tips](#paper-submission-tips)
- [Contact](#contact)

---

## Overview

**Note:**
- ⭐ **If you find this project useful, please consider giving it a <font color='orange'>STAR</font>!** ⭐
- If you encounter any <font color='red'>errors</font> or <font color='red'>issues</font>, feel free to open an issue or submit a pull request.

VulnBot is an advanced automated penetration testing framework that utilizes Large Language Models (LLMs) to replicate the workflow of human penetration testing teams within a multi-agent system. This innovative approach enhances efficiency, collaboration, and adaptability in security assessments.

![VulnBot Framework](images/model.png)

*This RAG implementation is based on [Langchain-Chatchat](https://github.com/chatchat-space/Langchain-Chatchat). Special thanks to the authors.*

## Core Contributions

- Multi-agent collaboration for autonomous penetration testing workflows.
- Role-specialized orchestration across planning, execution, and reporting.
- Optional RAG enhancement to improve domain recall and task consistency.
- Configurable runtime for local experimentation with reproducible setup steps.

## Proposed Research Extensions

To enable publishable novelty on top of this repository, we introduce one implemented extension and two experiment-ready directions:

1. Implemented: Hybrid Outcome Verification (HOV)
   - The planner no longer trusts a single yes/no judgement from the LLM.
   - A new verifier combines LLM judgement with execution-log heuristics and outputs a confidence score.
   - This is designed to reduce false-positive task completion in long attack chains.

2. Implemented: Adaptive interaction budget
   - Dynamically allocates per-role interaction counts based on verification confidence.
   - Low-confidence outcomes can automatically gain up to two extra iterations for recovery.

3. Implemented: Cross-role evidence passing
   - Each upstream role emits compact evidence packets from successful tasks.
   - Downstream roles receive packets in planning context to improve continuity and reduce repeated probing.

---

## Quick Start

### Prerequisites

Ensure your environment meets the following requirements before proceeding:

- **Programming Language:** Python 3.11.11
- **Package Manager:** Pip

### Installation

Install VulnBot using one of the following methods:

#### Build from Source

1. Clone the VulnBot repository:

   ```sh
   git clone https://github.com/KHenryAegis/VulnBot
   ```

2. Navigate to the project directory:

   ```sh
   cd VulnBot
   ```

3. Install the dependencies:

   ```sh
   pip install -r requirements.txt
   ```

### Configuration Guide

Before initializing VulnBot, you need to configure system settings. Refer to the [Configuration Guide](Configuration%20Guide.md) for detailed instructions on modifying:

- **Kali Linux configuration** (hostname, port, username, password)
- **MySQL database settings** (host, port, user, password, database)
- **LLM settings** (base_url, llm_model_name, api_key)
- **Enabling RAG** (set `enable_rag` to `true` and configure `milvus` and `kb_name`)

### Initialize the Project

Before using VulnBot, initialize the project:

```sh
python cli.py init
```

### Start the RAG Module

```sh
python cli.py start -a
```

### Run VulnBot

To execute VulnBot, use:

```sh
python cli.py vulnbot -m {max_interactions}
```

Replace `{max_interactions}` with the desired number of interactions.

## Experiment Reproduction

To improve result credibility for paper writing or review response, we recommend:

1. Prepare at least 3 benchmark targets with different vulnerability profiles.
2. Fix model and environment variables per run (same LLM model, prompt version, tool set).
3. Record per-task metrics:
   - task completion rate
   - valid vulnerability findings
   - false positive ratio
   - average runtime
4. Run multiple seeds or repeated trials and report mean plus variance.
5. Save final logs and generated reports for reproducibility evidence.

## Project Structure

```text
.
├── actions/       # Agent action implementations
├── config/        # Runtime and model configuration
├── db/            # Database utilities and schemas
├── experiment/    # Experiment scripts or artifacts
├── prompts/       # Prompt templates for multi-agent roles
├── rag/           # Retrieval-augmented generation modules
├── roles/         # Agent role definitions
├── server/        # Service entrypoints and backend logic
├── utils/         # Shared helper utilities
└── web/           # Web-related interface components
```

## Roadmap

- Add standardized benchmark runners and result aggregation scripts.
- Introduce stricter evaluation protocol for false-positive handling.
- Improve report generation format for direct appendix integration.
- Extend compatibility with more tool backends and local models.

---

## Citation

If you use VulnBot for academic purposes, please cite our [paper](https://arxiv.org/abs/2501.13411):

```
@misc{kong2025vulnbotautonomouspenetrationtesting,
      title={VulnBot: Autonomous Penetration Testing for a Multi-Agent Collaborative Framework}, 
      author={He Kong and Die Hu and Jingguo Ge and Liangxiong Li and Tong Li and Bingzhen Wu},
      year={2025},
      eprint={2501.13411},
      archivePrefix={arXiv},
      primaryClass={cs.SE},
      url={https://arxiv.org/abs/2501.13411}, 
}
```

## Paper Submission Tips

If you plan to submit a paper based on VulnBot, see `docs/paper_submission_kit.md` for:

- manuscript structure template
- experiment and ablation checklist
- rebuttal preparation checklist
- artifact and reproducibility packaging guidance

---

## Contact

If you have any questions or suggestions, please open an issue on GitHub. Contributions, discussions, and improvements are always welcome!
