# Phantom Personas

> **Experimental Project** | This is exploratory, not production-ready. Read [DISCLAIMER.md](DISCLAIMER.md) and [DYOR.md](DYOR.md) before using. No warranties. No professional advice. Use at your own risk.


**Synthetic users with memory, grudges, and boredom that stress-test your brand.**

User personas are dead. This repo builds AI-powered synthetic users that interact with your brand over simulated time. They remember. They get annoyed. They hold grudges. They churn.

Created by Dragoon

---

## Quick Start

```bash
git clone https://github.com/Dragoon0x/phantom-personas.git
cd phantom-personas
pip install -r requirements.txt
python engine/persona-engine.py archetypes/loyal-skeptic.yaml --simulate 90
python reports/simulation-report.py output/simulation-latest.json
```

## Archetypes

| Archetype | Behavior |
|-----------|----------|
| Loyal Skeptic | Loves you but questions everything |
| Silent Churner | Never complains, just leaves |
| Vocal Advocate | Tells everyone, good and bad |
| Price Sensitive | Loves product, fights price |
| Power User | Finds every edge case |
| Newcomer | First-time user, easily overwhelmed |
| Competitor Curious | Always comparing alternatives |
| Grudge Holder | One bad experience defines everything |

## Emotional State Machine

Negative experiences carry 2.5x the weight of positive ones (matching real human behavior research). Emotions decay over time but negative ones decay slower.

## Legal

This project is experimental. See [DISCLAIMER.md](DISCLAIMER.md), [DYOR.md](DYOR.md), and [LEGAL.md](LEGAL.md) for important information.

MIT License. See [LICENSE](LICENSE) for full terms.

---

*Part of the Agentic Brand Infrastructure collection by Dragoon*
