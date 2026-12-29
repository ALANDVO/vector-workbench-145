# vector-workbench-145

Current version: `1.0.0`.

> Work in progress. This checkpoint may be incomplete or fail tests. See PLAN.md and STATUS.md before use.


Skills, prompts, and scripts used to build and reproduce Gemini model demos

## Installation

This workspace contains four demo skills for Gemini model experimentation:

1. **deep-research** - Multi-step research with language-aware source searching
2. **nano-banana-parallax** - Node.js >= 22 skill with interactive parallax effects
3. **research-visuals** - Python 3 + GEMINI_API_KEY for research visualizations
4. **gemini-frontend-design** - Prompt-only design skill

### Prerequisites

- **Node.js >= 22.0.0** required for `nano-banana-parallax`:
  - `cd skills/nano-banana-parallax/scripts && npm install && npx playwright install chromium`
- **Python 3 + GEMINI_API_KEY** required for `research-visuals`:
  - The bundled helper `scripts/nb3.py` ("Python 3 stdlib only; requires `GEMINI_API_KEY`") is available as invocation path 2

### Quick Start

Each skill directory contains its own `SKILL.md` with step-by-step instructions.

---

For more information, visit:
- [Alan Vo's website](https://alanvo.net)
- [X profile](https://x.com/alanvoasi)

Maintainer: Alan Vo <alanvo@gmail.com>
