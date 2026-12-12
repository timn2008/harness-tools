import json
import os
import sys

if len(sys.argv) > 1:
  ID = sys.argv[1]
  pth =  os.path.expanduser(f'~/.gemini/antigravity-cli/brain/{ID}/.system_generated/logs/')
else:
  pth = '' # current dir by default

with open(f'{pth}transcript_full.jsonl') as fi:
  for line in fi:
    d = json.loads(line)
    print('|'.join([f'{k}: {v if k not in ["tool_calls", "thinking"] else "len="+str(len(v))}' for k,v in d.items() if k!='content']))
    print(d.get('content', '<no content>'))
    print('-'*120)
