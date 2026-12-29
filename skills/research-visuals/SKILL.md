# research-visuals Skill

## Overview
Python 3 + GEMINI_API_KEY skill for research visualizations with bundled helper scripts.

## Prerequisites
- Python 3.8+
- GEMINI_API_KEY environment variable set

## Installation
The skill includes a bundled helper script:
```bash
cd skills/research-visuals/scripts
# nb3.py uses Python 3 stdlib only; requires GEMINI_API_KEY
```

## Steps

### Step 1: Set Up API Key
```bash
export GEMINI_API_KEY=your_key_here
```

### Step 2: Run the Helper
```bash
python3 scripts/nb3.py
# or simply:
./scripts/nb3.py
```

### Step 3: Generate Visualizations
Create charts and graphs from research data.

## Usage
```bash
# From the skill directory
cd skills/research-visuals
python3 scripts/nb3.py --topic "Your topic" --output visualizations/
```
