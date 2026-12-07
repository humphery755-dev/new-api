#!/usr/bin/env node
/**
 * Phase 1: Graph Topology Analysis for Tour Builder
 * Reads graph JSON, computes structural properties, writes results.
 */

const fs = require('fs');

// ---------- Parse args ----------
const inputPath = process.argv[2];
const outputPath = process.argv[3];
if (!inputPath || !outputPath) {
  console.error('Usage: node ua-tour-analyze.js <input.json> <output.json>');
  process.exit(1);
}

// ---------- Read input ----------
let input;
try {
  input = JSON.parse(fs.readFileSync(inputPath, 'utf8'));
} catch (err) {
  console.error('Failed to read/parse input:', err.message);
  process.exit(1);
}

const { nodes, edges, layers } = input;

// ---------- Build lookup maps ----------
// Node ID -> node object
const nodeMap = new Map();
for (const n of nodes) {
  nodeMap.set(n.id, n);
}

// ---------- A. Fan-In Ranking ----------
// fanIn[targetId] = count of edges pointing TO it
const fanIn = new Map();
for (const n of nodes) {
  fanIn.set(n.id, 0);
}
for (const e of edges) {
  if (e.target && nodeMap.has(e.target)) {
    fanIn.set(e.target, (fanIn.get(e.target) || 0) + 1);
  }
}

// Filter to only file-type nodes (code files) for rankings, but include all
const fanInRanking = Array.from(fanIn.entries())
  .filter(([id]) => {
    const n = nodeMap.get(id);
    return n && (n.type === 'file' || n.type === 'config' || n.type === 'document' || n.type === 'service');
  })
  .map(([id, count]) => ({ id, fanIn: count, name: (nodeMap.get(id) || {}).name || id }))
  .sort((a, b) => b.fanIn - a.fanIn)
  .slice(0, 20);

// ---------- B. Fan-Out Ranking ----------
const fanOut = new Map();
for (const n of nodes) {
  fanOut.set(n.id, 0);
}
for (const e of edges) {
  if (e.source && nodeMap.has(e.source)) {
    fanOut.set(e.source, (fanOut.get(e.source) || 0) + 1);
  }
}

const fanOutRanking = Array.from(fanOut.entries())
  .filter(([id]) => {
    const n = nodeMap.get(id);
    return n && (n.type === 'file' || n.type === 'config' || n.type === 'document' || n.type === 'service');
  })
  .map(([id, count]) => ({ id, fanOut: count, name: (nodeMap.get(id) || {}).name || id }))
  .sort((a, b) => b.fanOut - a.fanOut)
  .slice(0, 20);

// ---------- C. Entry Point Candidates ----------
const entryFilePatterns = [
  'index.ts', 'index.js', 'main.ts', 'main.js', 'main.go', 'main.py', 'main.rs',
  'app.ts', 'app.js', 'app.py', 'server.ts', 'server.js', 'mod.rs',
  'manage.py', 'wsgi.py', 'asgi.py', 'run.py', '__main__.py',
  'Application.java', 'Main.java', 'Program.cs', 'config.ru', 'index.php',
  'App.swift', 'Application.kt', 'main.cpp', 'main.c'
];

// All fan-out values for percentile calculation (file nodes only)
const allFanOuts = [];
for (const n of nodes) {
  if (n.type === 'file') {
    const fo = fanOut.get(n.id) || 0;
    allFanOuts.push(fo);
  }
}
allFanOuts.sort((a, b) => b - a);
const fanOutTop10Threshold = allFanOuts[Math.floor(allFanOuts.length * 0.10)] || 0;

// All fan-in values for percentile calculation (file nodes only)
const allFanIns = [];
for (const n of nodes) {
  if (n.type === 'file') {
    const fi = fanIn.get(n.id) || 0;
    allFanIns.push(fi);
  }
}
allFanIns.sort((a, b) => a - b);
const fanInBottom25Threshold = allFanIns[Math.floor(allFanIns.length * 0.25)] || 0;

const entryCandidates = [];
for (const n of nodes) {
  let score = 0;
  const fileName = n.name || '';
  const filePath = n.filePath || '';

  if (n.type === 'file') {
    // Check name patterns
    for (const pattern of entryFilePatterns) {
      if (fileName === pattern) {
        score += 3;
        break;
      }
    }

    // Check if at root or one level deep
    const depth = (filePath.match(/\//g) || []).length;
    if (depth <= 1) {
      score += 1;
    }

    // High fan-out (top 10%)
    if ((fanOut.get(n.id) || 0) >= fanOutTop10Threshold) {
      score += 1;
    }

    // Low fan-in (bottom 25%)
    if ((fanIn.get(n.id) || 0) <= fanInBottom25Threshold) {
      score += 1;
    }
  } else if (n.type === 'document') {
    if (filePath === 'README.md') {
      score += 5;
    } else if (fileName.endsWith('.md') && filePath.split('/').length <= 1) {
      score += 2;
    }
  }

  if (score > 0) {
    entryCandidates.push({
      id: n.id,
      score,
      name: n.name,
      summary: n.summary || ''
    });
  }
}

entryCandidates.sort((a, b) => b.score - a.score);
const topEntryCandidates = entryCandidates.slice(0, 5);

// ---------- D. BFS Traversal ----------
// Find top code entry point (skip documents for BFS)
let bfsStartNode = null;
for (const ec of topEntryCandidates) {
  const node = nodeMap.get(ec.id);
  if (node && node.type === 'file') {
    bfsStartNode = ec.id;
    break;
  }
}

const bfsOrder = [];
const depthMap = new Map();
const byDepth = new Map();

if (bfsStartNode) {
  const visited = new Set();
  const queue = [{ id: bfsStartNode, depth: 0 }];
  visited.add(bfsStartNode);

  while (queue.length > 0) {
    const { id, depth } = queue.shift();
    bfsOrder.push(id);
    depthMap.set(id, depth);

    if (!byDepth.has(String(depth))) {
      byDepth.set(String(depth), []);
    }
    byDepth.get(String(depth)).push(id);

    // Follow imports and calls edges (forward)
    for (const e of edges) {
      if (e.source === id) {
        const target = e.target;
        if ((e.type === 'imports' || e.type === 'calls' || e.type === 'depends_on') &&
            !visited.has(target) && nodeMap.has(target)) {
          visited.add(target);
          queue.push({ id: target, depth: depth + 1 });
        }
      }
    }
  }
}

// Convert byDepth map to plain object with string keys
const byDepthObj = {};
for (const [k, v] of byDepth) {
  byDepthObj[k] = v;
}

// ---------- E. Non-Code File Inventory ----------
const nonCodeFiles = {
  documentation: [],
  infrastructure: [],
  data: [],
  config: []
};

for (const n of nodes) {
  if (n.type === 'document') {
    nonCodeFiles.documentation.push({
      id: n.id,
      name: n.name,
      summary: n.summary || ''
    });
  } else if (n.type === 'service' || n.type === 'pipeline' || n.type === 'resource') {
    nonCodeFiles.infrastructure.push({
      id: n.id,
      name: n.name,
      summary: n.summary || ''
    });
  } else if (n.type === 'table' || n.type === 'schema' || n.type === 'endpoint') {
    nonCodeFiles.data.push({
      id: n.id,
      name: n.name,
      summary: n.summary || ''
    });
  } else if (n.type === 'config') {
    nonCodeFiles.config.push({
      id: n.id,
      name: n.name,
      summary: n.summary || ''
    });
  }
}

// ---------- F. Tightly Coupled Clusters ----------
// Build adjacency for file nodes only
const fileNodeIds = new Set();
for (const n of nodes) {
  if (n.type === 'file') {
    fileNodeIds.add(n.id);
  }
}

// Build bidirectional pairs
const bidirectionalPairs = new Set();
const adjacency = new Map(); // node -> Set of neighbors

for (const n of nodes) {
  if (fileNodeIds.has(n.id)) {
    adjacency.set(n.id, new Set());
  }
}

for (const e of edges) {
  if (fileNodeIds.has(e.source) && fileNodeIds.has(e.target)) {
    if (e.type === 'imports' || e.type === 'calls' || e.type === 'depends_on') {
      adjacency.get(e.source).add(e.target);

      // Check if reverse edge also exists
      const hasReverse = edges.some(
        re => re.source === e.target && re.target === e.source &&
              (re.type === 'imports' || re.type === 'calls' || re.type === 'depends_on')
      );
      if (hasReverse) {
        const pair = [e.source, e.target].sort().join('|||');
        bidirectionalPairs.add(pair);
      }
    }
  }
}

// Build clusters from bidirectional pairs
const clusterMap = new Map(); // node -> cluster index
const clusters = [];
let clusterIdx = 0;

for (const pair of bidirectionalPairs) {
  const [a, b] = pair.split('|||');
  const clusterA = clusterMap.get(a);
  const clusterB = clusterMap.get(b);

  if (clusterA !== undefined && clusterB !== undefined) {
    // Both in clusters - merge if different
    if (clusterA !== clusterB) {
      clusters[clusterA].nodes.push(...clusters[clusterB].nodes);
      clusters[clusterA].edgeCount += clusters[clusterB].edgeCount + 2;
      for (const n of clusters[clusterB].nodes) {
        clusterMap.set(n, clusterA);
      }
      clusters[clusterB] = null;
    } else {
      clusters[clusterA].edgeCount += 2;
    }
  } else if (clusterA !== undefined) {
    clusterMap.set(b, clusterA);
    clusters[clusterA].nodes.push(b);
    clusters[clusterA].edgeCount += 2;
  } else if (clusterB !== undefined) {
    clusterMap.set(a, clusterB);
    clusters[clusterB].nodes.push(a);
    clusters[clusterB].edgeCount += 2;
  } else {
    clusterMap.set(a, clusterIdx);
    clusterMap.set(b, clusterIdx);
    clusters.push({ nodes: [a, b], edgeCount: 2 });
    clusterIdx++;
  }
}

// Clean up null entries
const validClusters = clusters.filter(c => c !== null);

// Expand clusters: add nodes connected to 2+ existing members
for (const cluster of validClusters) {
  if (cluster.nodes.length >= 5) continue; // don't over-expand
  const memberSet = new Set(cluster.nodes);
  const candidateCounts = new Map();
  for (const member of cluster.nodes) {
    const neighbors = adjacency.get(member) || new Set();
    for (const neighbor of neighbors) {
      if (!memberSet.has(neighbor)) {
        candidateCounts.set(neighbor, (candidateCounts.get(neighbor) || 0) + 1);
      }
    }
  }
  for (const [candidate, count] of candidateCounts) {
    if (count >= 2 && cluster.nodes.length < 5) {
      cluster.nodes.push(candidate);
    }
  }
}

const topClusters = validClusters
  .sort((a, b) => b.edgeCount - a.edgeCount)
  .slice(0, 10);

// ---------- G. Layer List ----------
const layerList = (layers || []).map(l => ({
  id: l.id,
  name: l.name,
  description: l.description || ''
}));

// ---------- H. Node Summary Index ----------
const nodeSummaryIndex = {};
for (const n of nodes) {
  nodeSummaryIndex[n.id] = {
    name: n.name || n.id,
    type: n.type || 'unknown',
    summary: n.summary || ''
  };
}

// ---------- Assemble results ----------
const results = {
  scriptCompleted: true,
  entryPointCandidates: topEntryCandidates,
  fanInRanking,
  fanOutRanking,
  bfsTraversal: {
    startNode: bfsStartNode,
    order: bfsOrder,
    depthMap: Object.fromEntries(depthMap),
    byDepth: byDepthObj
  },
  nonCodeFiles,
  clusters: topClusters.map(c => ({
    nodes: c.nodes.map(id => {
      const n = nodeMap.get(id);
      return { id, name: n ? n.name : id };
    }),
    edgeCount: c.edgeCount
  })),
  layers: {
    count: layerList.length,
    list: layerList
  },
  nodeSummaryIndex,
  totalNodes: nodes.length,
  totalEdges: edges.length
};

// ---------- Write output ----------
try {
  fs.writeFileSync(outputPath, JSON.stringify(results, null, 2), 'utf8');
} catch (err) {
  console.error('Failed to write output:', err.message);
  process.exit(1);
}

process.exit(0);
