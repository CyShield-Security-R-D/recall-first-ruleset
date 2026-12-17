const serialize = require('serialize-javascript');
const tools = { serialize };

function hydrationScript(storeState) {
  // ruleid: vygl.javascript.xss.serialize-javascript-unsafe
  const payload = serialize(storeState, { unsafe: true, isJSON: true });
  return `window.__STORE__ = ${payload}`;
}

function routeManifest(routes) {
  // ruleid: vygl.javascript.xss.serialize-javascript-unsafe
  return tools.serialize(routes, { space: 2, unsafe: true });
}

function hydrationScriptEscaped(storeState) {
  // ok: vygl.javascript.xss.serialize-javascript-unsafe
  const payload = serialize(storeState, { isJSON: true });
  return `window.__STORE__ = ${payload}`;
}

function routeManifestEscaped(routes) {
  // ok: vygl.javascript.xss.serialize-javascript-unsafe
  const compact = tools.serialize(routes, { unsafe: false });
  // ok: vygl.javascript.xss.serialize-javascript-unsafe
  const plain = serialize(routes);
  // ok: vygl.javascript.xss.serialize-javascript-unsafe
  const exported = exportArchive(routes, { unsafe: true });
  return [compact, plain, exported];
}
