"""Check packaged artifacts against the release manifest before local loading."""
import hashlib
import json
from pathlib import Path

def verify():
    records = json.loads(Path('models/registry.json').read_text())
    for item in records:
        actual = hashlib.sha256(Path(item['file']).read_bytes()).hexdigest()
        if actual != item['sha256']:
            raise ValueError(item['file'])
    return len(records)

if __name__ == '__main__':
    print(verify(), 'artifacts verified')
