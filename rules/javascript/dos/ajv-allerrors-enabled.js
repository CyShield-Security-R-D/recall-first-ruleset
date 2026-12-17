const Ajv = require('ajv');
const validators = require('ajv');

// ruleid: vygl.javascript.dos.ajv-allerrors-enabled
const signupValidator = new Ajv({ allErrors: true, coerceTypes: true });

// ruleid: vygl.javascript.dos.ajv-allerrors-enabled
const namespaced = new validators.Ajv({ strict: false, allErrors: true });

const verboseSettings = { useDefaults: true, allErrors: true };
// ruleid: vygl.javascript.dos.ajv-allerrors-enabled
const orderValidator = new Ajv(verboseSettings);

// ok: vygl.javascript.dos.ajv-allerrors-enabled
const failFast = new Ajv({ allErrors: false, coerceTypes: true });

// ok: vygl.javascript.dos.ajv-allerrors-enabled
const defaults = new Ajv();

const leanSettings = { useDefaults: true, removeAdditional: 'all' };
// ok: vygl.javascript.dos.ajv-allerrors-enabled
const profileValidator = new Ajv(leanSettings);

// ok: vygl.javascript.dos.ajv-allerrors-enabled
const formChecker = new FormChecker({ allErrors: true });

module.exports = { signupValidator, namespaced, orderValidator, failFast, defaults, profileValidator, formChecker };
