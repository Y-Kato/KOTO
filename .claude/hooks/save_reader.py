"""SubagentStop hook: keep each trial reader's final message exactly as written."""
import json
import os
import sys
from pathlib import Path

event = json.load(sys.stdin)
text = event.get('last_assistant_message')
if text:
    out = Path(os.environ.get('CLAUDE_PROJECT_DIR', '.')) / '.trial-run' / 'captured'
    out.mkdir(parents=True, exist_ok=True)
    name = ''.join(c for c in str(event.get('agent_id', 'unknown')) if c.isalnum() or c in '-_')
    n = 1
    while (out / f'{name}-{n}.txt').exists():
        n += 1
    (out / f'{name}-{n}.txt').write_text(text, encoding='utf-8')
