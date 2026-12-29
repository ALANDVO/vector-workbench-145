# nano-banana-3 Reference

## Python 3 Helper Script

The bundled helper `scripts/nb3.py` is available as invocation path 2 for research-visuals.

### Requirements
- Python 3.8+
- `GEMINI_API_KEY` environment variable set
- Python 3 stdlib only (no external dependencies)

### Usage
```python
from nb3 import research_visualize

result = research_visualize(topic="Your topic", language="en")
print(result)
```
