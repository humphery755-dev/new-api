#!/usr/bin/env node
/**
 * Architecture Analyzer — Phase 1: Structural Analysis Script
 *
 * Computes directory grouping, import adjacency, cross-category dependencies,
 * inter/intra-group densities, pattern matching, deployment topology, and more.
 */

const fs = require('fs');
const path = require('path');

// ── Parse args ──────────────────────────────────────────────────────────────
const inputPath = process.argv[2];
const outputPath = process.argv[3];
if (!inputPath || !outputPath) {
  console.error('Usage: node ua-arch-analyze.js <input.json> <output.json>');
  process.exit(1);
}

// ── Load data ───────────────────────────────────────────────────────────────
let data;
try {
  data = JSON.parse(fs.readFileSync(inputPath, 'utf8'));
} catch (e) {
  console.error('Failed to read input:', e.message);
  process.exit(1);
}

const { fileNodes, importEdges, allEdges } = data;

if (!fileNodes || !importEdges || !allEdges) {
  console.error('Input must contain fileNodes, importEdges, and allEdges');
  process.exit(1);
}

// ── Build lookup maps ──────────────────────────────────────────────────────
const nodeMap = new Map();       // id -> node
const fileNodesSet = new Set();  // all file-level node IDs
for (const n of fileNodes) {
  nodeMap.set(n.id, n);
  fileNodesSet.add(n.id);
}

// ── A. Directory Grouping ───────────────────────────────────────────────────

// Compute common path prefix across all file-path nodes
const filePaths = fileNodes
  .map(n => n.filePath || '')
  .filter(p => p.length > 0);

function commonPrefix(paths) {
  if (paths.length === 0) return '';
  const parts = paths.map(p => p.split('/'));
  let prefix = [];
  for (let i = 0; i < Math.min(...parts.map(p => p.length)); i++) {
    const seg = parts[0][i];
    if (parts.every(p => p[i] === seg)) {
      prefix.push(seg);
    } else {
      break;
    }
  }
  return prefix.join('/');
}

const commonPref = commonPrefix(filePaths);
const commonPrefLen = commonPref ? commonPref.split('/').length : 0;

function getTopLevelGroup(filePath) {
  if (!filePath) return 'root';
  const parts = filePath.split('/');
  if (parts.length <= commonPrefLen) return 'root';
  return parts[commonPrefLen];
}

const directoryGroups = {};
for (const node of fileNodes) {
  const fp = node.filePath || '';
  const group = getTopLevelGroup(fp);
  if (!directoryGroups[group]) {
    directoryGroups[group] = [];
  }
  directoryGroups[group].push(node.id);
}

// ── B. Node Type Grouping ───────────────────────────────────────────────────
const nodeTypeGroups = {};
for (const node of fileNodes) {
  const t = node.type;
  if (!nodeTypeGroups[t]) {
    nodeTypeGroups[t] = [];
  }
  nodeTypeGroups[t].push(node.id);
}

// ── C. Import Adjacency ─────────────────────────────────────────────────────
// fanOut: how many files this file imports
// fanIn: how many files import this file
const fanOut = {};
const fanIn = {};
const adjacencyOut = new Map(); // source -> set of targets
const adjacencyIn = new Map();  // target -> set of sources

for (const node of fileNodes) {
  fanOut[node.id] = 0;
  fanIn[node.id] = 0;
  adjacencyOut.set(node.id, new Set());
  adjacencyIn.set(node.id, new Set());
}

for (const edge of importEdges) {
  const src = edge.source;
  const tgt = edge.target;
  if (adjacencyOut.has(src)) {
    adjacencyOut.get(src).add(tgt);
    fanOut[src] = adjacencyOut.get(src).size;
  }
  if (adjacencyIn.has(tgt)) {
    adjacencyIn.get(tgt).add(src);
    fanIn[tgt] = adjacencyIn.get(tgt).size;
  }
}

// Top fan-in / fan-out
const topFanIn = Object.entries(fanIn)
  .sort((a, b) => b[1] - a[1])
  .slice(0, 20);
const topFanOut = Object.entries(fanOut)
  .sort((a, b) => b[1] - a[1])
  .slice(0, 20);

// Per-directory-group imports
const groupImportOut = {}; // group -> { otherGroup -> count }
const groupImportIn = {};  // group -> { otherGroup -> count }
for (const g of Object.keys(directoryGroups)) {
  groupImportOut[g] = {};
  groupImportIn[g] = {};
}

for (const edge of importEdges) {
  const src = edge.source;
  const tgt = edge.target;
  const srcNode = nodeMap.get(src);
  const tgtNode = nodeMap.get(tgt);
  if (!srcNode || !tgtNode) continue;
  const srcGroup = getTopLevelGroup(srcNode.filePath || '');
  const tgtGroup = getTopLevelGroup(tgtNode.filePath || '');
  if (srcGroup === tgtGroup) continue; // skip intra-group for inter-group count
  groupImportOut[srcGroup] = groupImportOut[srcGroup] || {};
  groupImportOut[srcGroup][tgtGroup] = (groupImportOut[srcGroup][tgtGroup] || 0) + 1;
  groupImportIn[tgtGroup] = groupImportIn[tgtGroup] || {};
  groupImportIn[tgtGroup][srcGroup] = (groupImportIn[tgtGroup][srcGroup] || 0) + 1;
}

// ── D. Cross-Category Dependency Analysis ───────────────────────────────────
const crossCategoryEdges = {}; // "fromType->toType edgeType" -> count

for (const edge of allEdges) {
  const src = edge.source;
  const tgt = edge.target;
  const srcNode = nodeMap.get(src);
  const tgtNode = nodeMap.get(tgt);
  if (!srcNode || !tgtNode) continue;
  if (srcNode.type === tgtNode.type) continue; // same-type edges aren't cross-category
  const key = `${srcNode.type}->${tgtNode.type} ${edge.type}`;
  crossCategoryEdges[key] = (crossCategoryEdges[key] || 0) + 1;
}

const crossCategoryList = Object.entries(crossCategoryEdges)
  .map(([key, count]) => {
    const m = key.match(/^(.+?)->(.+?) (.+)$/);
    return { fromType: m[1], toType: m[2], edgeType: m[3], count };
  })
  .sort((a, b) => b.count - a.count);

// ── E. Inter-Group Import Frequency ─────────────────────────────────────────
const interGroupImports = [];
for (const [fromGroup, targets] of Object.entries(groupImportOut)) {
  for (const [toGroup, count] of Object.entries(targets)) {
    interGroupImports.push({ from: fromGroup, to: toGroup, count });
  }
}
interGroupImports.sort((a, b) => b.count - a.count);

// ── F. Intra-Group Import Density ───────────────────────────────────────────
const intraGroupDensity = {};
for (const [group, nodeIds] of Object.entries(directoryGroups)) {
  const idSet = new Set(nodeIds);
  let internalEdges = 0;
  let totalEdges = 0;
  for (const edge of importEdges) {
    const src = edge.source;
    const tgt = edge.target;
    const srcIn = idSet.has(src);
    const tgtIn = idSet.has(tgt);
    if (srcIn && tgtIn) {
      internalEdges++;
      totalEdges++;
    } else if (srcIn || tgtIn) {
      totalEdges++;
    }
  }
  intraGroupDensity[group] = {
    internalEdges,
    totalEdges,
    density: totalEdges > 0 ? internalEdges / totalEdges : 0
  };
}

// ── G. Directory Pattern Matching ───────────────────────────────────────────
const dirPatterns = {
  'routes': 'api', 'api': 'api', 'controllers': 'api', 'endpoints': 'api',
  'handlers': 'api', 'controller': 'api', 'routers': 'api', 'serializers': 'api',
  'blueprints': 'api',
  'services': 'service', 'core': 'service', 'lib': 'service', 'domain': 'service',
  'logic': 'service', 'signals': 'service', 'composables': 'service',
  'internal': 'service', 'src/main/java': 'service', 'mailers': 'service',
  'jobs': 'service', 'channels': 'service',
  'models': 'data', 'db': 'data', 'data': 'data', 'persistence': 'data',
  'repository': 'data', 'entities': 'data', 'migrations': 'data',
  'entity': 'data', 'sql': 'data', 'database': 'data', 'schema': 'data',
  'components': 'ui', 'views': 'ui', 'pages': 'ui', 'ui': 'ui',
  'layouts': 'ui', 'screens': 'ui',
  'middleware': 'middleware', 'plugins': 'middleware', 'interceptors': 'middleware',
  'guards': 'middleware',
  'utils': 'utility', 'helpers': 'utility', 'common': 'utility',
  'shared': 'utility', 'tools': 'utility', 'templatetags': 'utility',
  'pkg': 'utility',
  'config': 'config', 'constants': 'config', 'env': 'config', 'settings': 'config',
  'management': 'config', 'commands': 'config', 'setting': 'config',
  '__tests__': 'test', 'test': 'test', 'tests': 'test', 'spec': 'test',
  'specs': 'test', 'src/test/java': 'test',
  'types': 'types', 'interfaces': 'types', 'schemas': 'types',
  'contracts': 'types', 'dtos': 'types', 'dto': 'types',
  'hooks': 'hooks',
  'store': 'state', 'state': 'state', 'reducers': 'state',
  'actions': 'state', 'slices': 'state',
  'assets': 'assets', 'static': 'assets', 'public': 'assets',
  'cmd': 'entry', 'bin': 'entry',
  'relay': 'relay',
  'docs': 'documentation', 'documentation': 'documentation', 'wiki': 'documentation',
  'deploy': 'infrastructure', 'deployment': 'infrastructure',
  'infra': 'infrastructure', 'infrastructure': 'infrastructure',
  '.github': 'ci-cd', '.gitlab': 'ci-cd', '.circleci': 'ci-cd',
  'k8s': 'infrastructure', 'kubernetes': 'infrastructure',
  'helm': 'infrastructure', 'charts': 'infrastructure',
  'terraform': 'infrastructure', 'tf': 'infrastructure',
  'docker': 'infrastructure',
  'web': 'web',
  'electron': 'desktop',
  'i18n': 'i18n',
  'oauth': 'oauth',
  'constant': 'config',
  'constants': 'config',
  'features': 'ui',
};

// File-level patterns
function matchFilePattern(filePath, name) {
  if (!filePath) return null;
  const basename = filePath.split('/').pop() || '';

  // Test files
  if (/\.(test|spec)\.(ts|js|jsx|tsx|go|py|java|cs|rb|php)/.test(basename)) return 'test';
  if (/^test_/.test(basename) || /_test\.go$/.test(basename) || /Test\.java$/.test(basename) ||
      /Test\.php$/.test(basename) || /Tests\.cs$/.test(basename) || /_spec\.rb$/.test(basename)) return 'test';

  // TypeScript declaration files
  if (/\.d\.ts$/.test(basename)) return 'types';

  // Index/init at root
  if (/^(index\.(ts|js|jsx|tsx))$/.test(basename)) return 'entry';
  if (/^__init__\.py$/.test(basename)) return 'entry';

  // Django / Python entry
  if (/^manage\.py$/.test(basename) && filePath.split('/').length <= 2) return 'entry';
  if (/^(wsgi|asgi)\.py$/.test(basename)) return 'config';

  // Go entry
  if (/^cmd\/[^/]+\/main\.go$/.test(filePath)) return 'entry';

  // Rust entry
  if (/^(main|lib)\.rs$/.test(basename) && filePath.startsWith('src/')) return 'entry';

  // Java/C# entry
  if (/^(Application\.java|Program\.cs)$/.test(basename)) return 'entry';

  // Ruby Rack
  if (/^config\.ru$/.test(basename)) return 'entry';

  // Language config
  if (/^(Cargo\.toml|go\.mod|go\.sum|Gemfile|pom\.xml|build\.gradle|composer\.json)$/.test(basename)) return 'config';

  // Docker
  if (/^Dockerfile/.test(basename) || /^docker-compose/.test(basename)) return 'infrastructure';

  // Terraform
  if (/\.tf$/.test(basename) || /\.tfvars$/.test(basename)) return 'infrastructure';

  // CI/CD
  if (/\.github\/workflows\//.test(filePath) || /\.gitlab-ci\.yml$/.test(basename) || /^Jenkinsfile$/.test(basename)) return 'ci-cd';

  // SQL
  if (/\.sql$/.test(basename)) return 'data';

  // GraphQL / Protobuf
  if (/\.(graphql|gql|proto)$/.test(basename)) return 'types';

  // Docs
  if (/\.(md|rst)$/.test(basename)) return 'documentation';

  // Makefile
  if (/^Makefile$/.test(basename)) return 'infrastructure';

  return null;
}

const patternMatches = {};
for (const [group, nodeIds] of Object.entries(directoryGroups)) {
  // First check directory name
  const dirMatch = dirPatterns[group] || null;
  if (dirMatch) {
    patternMatches[group] = dirMatch;
    continue;
  }
  // If no dir match, check file patterns
  const sampleNode = nodeMap.get(nodeIds[0]);
  if (sampleNode) {
    const fileMatch = matchFilePattern(sampleNode.filePath, sampleNode.name);
    if (fileMatch) {
      patternMatches[group] = fileMatch;
      continue;
    }
  }
  patternMatches[group] = 'unknown';
}

// ── H. Deployment Topology Detection ────────────────────────────────────────
const infraFiles = [];
let hasDockerfile = false;
let hasCompose = false;
let hasK8s = false;
let hasTerraform = false;
let hasCI = false;

for (const node of fileNodes) {
  const fp = node.filePath || '';
  const nm = (node.name || '').toLowerCase();
  if (nm.startsWith('dockerfile')) { hasDockerfile = true; infraFiles.push(node.id); }
  if (/^docker-compose/.test(nm)) { hasCompose = true; infraFiles.push(node.id); }
  if (/k8s|kubernetes|helm|chart/.test(fp)) { hasK8s = true; infraFiles.push(node.id); }
  if (/\.tf|terraform/.test(fp)) { hasTerraform = true; infraFiles.push(node.id); }
  if (/\.github\/|\.gitlab|jenkins|circleci/.test(fp)) { hasCI = true; infraFiles.push(node.id); }
}

const deploymentTopology = {
  hasDockerfile,
  hasCompose,
  hasK8s,
  hasTerraform,
  hasCI,
  infraFiles
};

// ── I. Data Pipeline Detection ──────────────────────────────────────────────
const schemaFiles = [];
const migrationFiles = [];
const dataModelFiles = [];
const apiHandlerFiles = [];

for (const node of fileNodes) {
  const fp = node.filePath || '';
  const nm = (node.name || '').toLowerCase();
  if (/\.(graphql|gql|proto)$/.test(nm)) schemaFiles.push(node.id);
  if (/migration|migrate/.test(fp) && /\.(sql|go|ts|js|py)$/.test(fp)) migrationFiles.push(node.id);
  if (/model/.test(fp) && /\.(go|ts|tsx|js|py|java)$/.test(fp)) dataModelFiles.push(node.id);
  if (/(route|controller|handler|endpoint|api)/.test(fp) && /\.(go|ts|tsx|js|py|java)$/.test(fp)) apiHandlerFiles.push(node.id);
}

const dataPipeline = {
  schemaFiles,
  migrationFiles,
  dataModelFiles,
  apiHandlerFiles
};

// ── J. Documentation Coverage ───────────────────────────────────────────────
let groupsWithDocs = 0;
const undocumentedGroups = [];

for (const [group, nodeIds] of Object.entries(directoryGroups)) {
  let hasDoc = false;
  for (const id of nodeIds) {
    const node = nodeMap.get(id);
    if (!node) continue;
    const fp = node.filePath || '';
    const nm = (node.name || '').toLowerCase();
    if (nm === 'readme.md' || (fp.startsWith('docs/') && nm.endsWith('.md'))) {
      hasDoc = true;
      break;
    }
  }
  if (hasDoc) {
    groupsWithDocs++;
  } else if (group !== 'root') {
    undocumentedGroups.push(group);
  }
}

const totalGroups = Object.keys(directoryGroups).length;
const docCoverage = {
  groupsWithDocs,
  totalGroups,
  coverageRatio: totalGroups > 0 ? groupsWithDocs / totalGroups : 0,
  undocumentedGroups
};

// ── K. Dependency Direction ─────────────────────────────────────────────────
const dependencyDirection = [];

for (const imp of interGroupImports) {
  // Find reverse import count
  const reverse = interGroupImports.find(
    r => r.from === imp.to && r.to === imp.from
  );
  const reverseCount = reverse ? reverse.count : 0;
  // If A imports B more than B imports A, A depends on B
  if (imp.count > reverseCount && imp.from !== imp.to) {
    // Avoid duplicates
    const exists = dependencyDirection.find(
      d => d.dependent === imp.from && d.dependsOn === imp.to
    );
    if (!exists) {
      dependencyDirection.push({
        dependent: imp.from,
        dependsOn: imp.to,
        forwardCount: imp.count,
        reverseCount
      });
    }
  }
}
dependencyDirection.sort((a, b) => b.forwardCount - a.forwardCount);

// ── File Stats ──────────────────────────────────────────────────────────────
const filesPerGroup = {};
for (const [group, nodeIds] of Object.entries(directoryGroups)) {
  filesPerGroup[group] = nodeIds.length;
}

const nodeTypeCounts = {};
for (const [type, ids] of Object.entries(nodeTypeGroups)) {
  nodeTypeCounts[type] = ids.length;
}

const fileStats = {
  totalFileNodes: fileNodes.length,
  filesPerGroup,
  nodeTypeCounts
};

// ── Top fan-in/fan-out (as objects for output) ─────────────────────────────
const fileFanIn = Object.fromEntries(topFanIn);
const fileFanOut = Object.fromEntries(topFanOut);

// ── Output ──────────────────────────────────────────────────────────────────
const result = {
  scriptCompleted: true,
  directoryGroups,
  nodeTypeGroups,
  crossCategoryEdges: crossCategoryList,
  interGroupImports,
  intraGroupDensity,
  patternMatches,
  deploymentTopology,
  dataPipeline,
  docCoverage,
  dependencyDirection,
  fileStats,
  fileFanIn,
  fileFanOut
};

fs.writeFileSync(outputPath, JSON.stringify(result, null, 2));
console.log(`Written analysis results to ${outputPath}`);
console.log(`Directory groups: ${Object.keys(directoryGroups).length}`);
console.log(`Node type groups: ${Object.keys(nodeTypeGroups).length}`);
console.log(`Cross-category edges: ${crossCategoryList.length}`);
console.log(`Inter-group imports: ${interGroupImports.length}`);
