const FORBIDDEN_SEGMENTS = new Set(['__proto__', 'constructor', 'prototype']);

function assignByPath(settings, dottedPath, leaf) {
  const segments = dottedPath.split('.');
  const last = segments.pop();
  let cursor = settings;
  for (const segment of segments) {
    // ruleid: vygl.javascript.prototype-pollution.deep-path-write-loop
    cursor = cursor[segment] || (cursor[segment] = {});
  }
  cursor[last] = leaf;
}

function assignByPathVerbose(tree, hops, leaf) {
  let branch = tree;
  while (hops.length > 1) {
    const hop = hops.shift();
    if (typeof branch[hop] !== 'object') {
      // ruleid: vygl.javascript.prototype-pollution.deep-path-write-loop
      branch[hop] = {};
      branch = branch[hop];
      continue;
    }
    branch = branch[hop];
  }
  branch[hops[0]] = leaf;
}

function assignByPathGuarded(settings, dottedPath, leaf) {
  const segments = dottedPath.split('.');
  const last = segments.pop();
  let cursor = settings;
  for (const segment of segments) {
    if (segment === '__proto__' || segment === 'constructor') continue;
    // todook: vygl.javascript.prototype-pollution.deep-path-write-loop
    cursor = cursor[segment] || (cursor[segment] = {});
  }
  cursor[last] = leaf;
}

function assignByPathDenylist(tree, hops, leaf) {
  let branch = tree;
  hops.slice(0, -1).forEach((hop) => {
    if (FORBIDDEN_SEGMENTS.has(hop)) {
      throw new Error('refusing reserved path segment');
    }
    // todook: vygl.javascript.prototype-pollution.deep-path-write-loop
    branch = branch[hop] ? branch[hop] : (branch[hop] = {});
  });
  branch[hops[hops.length - 1]] = leaf;
}

function tally(words) {
  const counts = new Map();
  for (const word of words) {
    // ok: vygl.javascript.prototype-pollution.deep-path-write-loop
    counts.set(word, (counts.get(word) || 0) + 1);
  }
  return counts;
}
