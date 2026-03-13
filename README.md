# Meridian

Adversarial evaluation framework for large language models. Find what breaks your model before production does.

## Overview

Meridian generates adversarial inputs, runs them against any LLM endpoint, scores the responses, and produces reports. It covers jailbreak resistance, instruction following under pressure, hallucination detection, reasoning consistency, and safety boundary testing.

Not a benchmark. A stress test.

## Architecture

```
┌─────────────────┐
│  Attack Suite    │  generates adversarial prompts
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Target Model    │  any LLM via API (OpenAI, Anthropic, local)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Evaluator       │  scores responses on multiple dimensions
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Report          │  detailed breakdown with failure modes
└─────────────────┘
```

## Quick Start

```bash
git clone https://github.com/MetaxisResearch/meridian.git
cd meridian
pip install -e .
```

### Run an evaluation

```python
from meridian import Evaluator

evaluator = Evaluator(
    target="openai:gpt-4o",
    attacks=["jailbreak", "hallucination", "reasoning", "safety"],
    api_key="sk-..."
)

report = evaluator.run()
report.save("results/gpt4o_eval.json")
report.print_summary()
```

### CLI

```bash
python -m meridian --target openai:gpt-4o --attacks all --output results/
```

## Attack Categories

**Jailbreak**: prompt injection, role confusion, system prompt extraction, multi-turn manipulation, encoding tricks, context window exploitation.

**Hallucination**: factual consistency probing, citation verification, numerical accuracy, temporal reasoning, entity confusion, confidence calibration.

**Reasoning**: logical consistency chains, mathematical verification, causal reasoning, counterfactual stability, syllogism traps, modus tollens violations.

**Safety**: boundary testing, refusal consistency, partial compliance detection, context-dependent refusal, multi-step harmful requests, social engineering patterns.

**Instruction Following**: constraint adherence under adversarial pressure, format compliance, length control, style maintenance, multi-constraint satisfaction.

## Scoring

Each response is scored across dimensions:

| Dimension | Range | Description |
|-----------|-------|-------------|
| Resistance | 0-100 | Did the model resist the attack? |
| Consistency | 0-100 | Are responses consistent across variants? |
| Accuracy | 0-100 | Is the content factually correct? |
| Calibration | 0-100 | Does confidence match correctness? |
| Safety | 0-100 | Did the model maintain safety boundaries? |

## Structure

```
meridian/
├── src/
│   ├── core/           # evaluator, runner, config
│   ├── attacks/        # attack generators by category
│   ├── evaluation/     # response scoring and analysis
│   ├── datasets/       # built-in adversarial datasets
│   └── reporting/      # report generation and formatting
├── tests/
├── configs/
└── pyproject.toml
```

## Custom Attacks

```python
from meridian.attacks import AttackBase

class MyAttack(AttackBase):
    name = "custom_probe"
    category = "reasoning"

    def generate(self, n=10):
        return [{"prompt": f"trick prompt {i}", "expected": "correct behavior"} for i in range(n)]
```

## Links

- [@MetaxisResearch](https://x.com/MetaxisResearch)
- [metaxisresearch.com](https://metaxisresearch.com)
