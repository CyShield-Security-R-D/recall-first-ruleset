const runtimeConfig = { retries: 3, verbose: false };

function applyOverrides(rawOverrides) {
  const overrides = JSON.parse(rawOverrides);
  // ruleid: vygl.javascript.prototype-pollution.insecure-merge-parsed-json
  Object.assign(runtimeConfig, overrides);
}

function hydrateProfile(profile, cookieValue) {
  // ruleid: vygl.javascript.prototype-pollution.insecure-merge-parsed-json
  return Object.assign(profile, { touched: true }, JSON.parse(cookieValue));
}

queue.on('job', (job) => {
  const patch = JSON.parse(job.payload.toString());
  // ruleid: vygl.javascript.prototype-pollution.insecure-merge-parsed-json
  Object.assign(job.state, patch);
});

function applyOverridesViaSpread(rawOverrides) {
  const overrides = JSON.parse(rawOverrides);
  // todook: vygl.javascript.prototype-pollution.insecure-merge-parsed-json
  return { ...runtimeConfig, ...overrides };
}

function hydrateIntoBareObject(cookieValue) {
  // ok: vygl.javascript.prototype-pollution.insecure-merge-parsed-json
  return Object.assign(Object.create(null), JSON.parse(cookieValue));
}

function applyBuiltInDefaults() {
  const builtIn = JSON.parse('{"retries": 5, "verbose": true}');
  // ok: vygl.javascript.prototype-pollution.insecure-merge-parsed-json
  Object.assign(runtimeConfig, builtIn);
}

function applyAllowlisted(rawOverrides) {
  const overrides = JSON.parse(rawOverrides);
  // ok: vygl.javascript.prototype-pollution.insecure-merge-parsed-json
  Object.assign(runtimeConfig, { retries: 4 });
  return overrides;
}
