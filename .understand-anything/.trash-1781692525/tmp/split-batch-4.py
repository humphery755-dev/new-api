#!/usr/bin/env python3
"""Split batch-4.json into 3 parts."""
import json

with open('/home/humphery/workspace/new-api-dev/.understand-anything/intermediate/batch-4.json') as f:
    data = json.load(f)

# Get unique file paths from nodes, sorted alphabetically
file_paths = sorted(set(
    n.get('filePath', '') for n in data['nodes']
    if n.get('filePath')
))
print(f"Total files: {len(file_paths)}")

# Split into 3 chunks
parts = 3
chunk_size = -(-len(file_paths) // parts)  # ceil division
print(f"Chunk size: {chunk_size}")

chunks = []
for i in range(parts):
    start = i * chunk_size
    end = min(start + chunk_size, len(file_paths))
    chunks.append(set(file_paths[start:end]))
    print(f"Part {i+1}: {len(chunks[-1])} files")

# For each part:
# - All nodes whose filePath is in this part's files
# - All edges whose source is in this part's nodes
for k, chunk in enumerate(chunks):
    part_nodes = []
    source_ids = set()
    for n in data['nodes']:
        fp = n.get('filePath', '')
        if fp in chunk:
            part_nodes.append(n)
            source_ids.add(n['id'])

    # For non-file nodes (function/class), also check their filePath
    for n in data['nodes']:
        if n['id'] not in source_ids and n.get('type') not in ('file', 'config', 'document', 'service', 'pipeline', 'schema', 'resource'):
            fp = n.get('filePath', '')
            if fp in chunk:
                part_nodes.append(n)
                source_ids.add(n['id'])

    part_edges = [e for e in data['edges'] if e['source'] in source_ids]

    part_output = {"nodes": part_nodes, "edges": part_edges}
    part_path = f'/home/humphery/workspace/new-api-dev/.understand-anything/intermediate/batch-4-part-{k+1}.json'
    with open(part_path, 'w') as f:
        json.dump(part_output, f, indent=2, ensure_ascii=False)
    print(f"Part {k+1}: {len(part_nodes)} nodes, {len(part_edges)} edges -> {part_path}")

# Remove the single-part file since we're doing multi-part
import os
os.remove('/home/humphery/workspace/new-api-dev/.understand-anything/intermediate/batch-4.json')
print("Removed single-part batch-4.json")
