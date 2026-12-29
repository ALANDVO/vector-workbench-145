# deep-research Skill

## Overview
Multi-step research skill for Gemini model demos with language-aware source searching.

## Prerequisites
- GEMINI_API_KEY environment variable set
- Internet access for web search

## Steps

### Step 1: Initialize Research
Set up the research parameters including topic and language preference.

### Step 2: Search Sources
> **When the topic or the user is non-English, search in the user's language as well as English, and prefer primary sources in the relevant local language(s) where they exist.**
- Search in English
- **If topic or user is non-English**: search in the user's language as well as English
- Prefer primary sources in relevant local language(s) where they exist

### Step 3: Synthesize Report
Compile findings into a structured report. The report language matches the user's language (per issue #8).

### Step 4: Generate Visualizations
Create charts and graphs to illustrate key findings.

## Language Support
- Research sources are searched in both English and the user's language
- Primary sources in local languages are preferred when available
- Final report language adapts to user language (see issue #8 for language matching)

## Usage
```bash
# Set your API key
export GEMINI_API_KEY=your_key_here

# Run research on a topic
./skills/deep-research/SKILL.md --topic "Your research topic" --language "en"
```
