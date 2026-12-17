const draftsByUser = {};
const labelColours = {};

function saveDraft(req, res) {
  // ruleid: vygl.javascript.prototype-pollution.dynamic-key-assignment
  draftsByUser[req.params.owner] = req.body.text;
  res.sendStatus(202);
}

function recolourLabel(req, res) {
  const labelKey = req.query.label;
  const shade = req.query.shade;
  // ruleid: vygl.javascript.prototype-pollution.dynamic-key-assignment
  labelColours[labelKey] = shade;
  res.json(labelColours);
}

function rememberDevice(req, res) {
  const registry = loadRegistry();
  // ruleid: vygl.javascript.prototype-pollution.dynamic-key-assignment
  registry[req.cookies.deviceId] = Date.now();
  res.end();
}

function recolourLabelChecked(req, res) {
  const labelKey = req.query.label;
  if (labelKey !== '__proto__' && labelKey !== 'constructor') {
    // ok: vygl.javascript.prototype-pollution.dynamic-key-assignment
    labelColours[labelKey] = req.query.shade;
  }
  res.json(labelColours);
}

function reorderRow(req, res) {
  const rows = loadRows();
  const position = parseInt(req.params.position, 10);
  // ok: vygl.javascript.prototype-pollution.dynamic-key-assignment
  rows[position] = req.body.row;
  // ok: vygl.javascript.prototype-pollution.dynamic-key-assignment
  rows.meta['editedBy'] = req.headers['x-editor'];
  const lookup = new Map();
  // ok: vygl.javascript.prototype-pollution.dynamic-key-assignment
  lookup.set(req.params.owner, req.body.row);
  res.json(rows);
}
