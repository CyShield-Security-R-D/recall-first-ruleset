// Replace global fetch with a recorder that never touches the network.
function recordingFetch() {
  const calls = [];
  const original = globalThis.fetch;
  globalThis.fetch = async (url, opts = {}) => {
    calls.push({ url: String(url), redirect: opts.redirect });
    return new Response("<title>Example</title>", { status: 200 });
  };
  return { calls, restore: () => { globalThis.fetch = original; } };
}

function fakeRes() {
  const out = {};
  return {
    out,
    json(v) { out.body = v; return this; },
    status(c) { out.status = c; return this; },
  };
}

module.exports = { recordingFetch, fakeRes };
