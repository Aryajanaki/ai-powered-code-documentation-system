import json
from collections import defaultdict

with open('semantic_records.json') as f:
    records = json.load(f)

file_counts = defaultdict(int)
for r in records:
    if r.get('type') == 'function':
        fname = r['file'].split('\\')[-1].split('/')[-1]
        file_counts[fname] += 1

print("Functions per file:")
for fname, count in sorted(file_counts.items()):
    print(f"  {fname}: {count} functions")

errors = [r for r in records if r.get('type') == 'error']
print(f"\nErrors: {len(errors)}")
for e in errors:
    fname = e['file'].split('\\')[-1].split('/')[-1]
    print(f"  {fname}: {e['error']}")