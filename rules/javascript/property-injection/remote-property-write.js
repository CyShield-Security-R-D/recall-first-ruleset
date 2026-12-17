const preferences = {};
const featureToggles = { beta: false, darkMode: false };
const EDITABLE = ['darkMode', 'compactView'];

router.post('/preferences', (req, res) => {
  // ruleid: vygl.javascript.property-injection.remote-property-write
  preferences[req.body.setting] = req.body.value;
  res.sendStatus(204);
});

router.get('/toggle', (req, res) => {
  const toggleName = req.query.name;
  // ruleid: vygl.javascript.property-injection.remote-property-write
  featureToggles[toggleName] = true;
  res.json(featureToggles);
});

router.post('/bulk', (req, res) => {
  const { field, amount } = req.body;
  // ruleid: vygl.javascript.property-injection.remote-property-write
  res.locals.totals[field] = amount;
  res.end();
});

router.post('/preferences/safe', (req, res) => {
  // ok: vygl.javascript.property-injection.remote-property-write
  preferences['pref_' + req.body.setting] = req.body.value;
  const slot = Number(req.query.slot);
  // ok: vygl.javascript.property-injection.remote-property-write
  res.locals.slots[slot] = req.body.value;
  res.sendStatus(204);
});

router.get('/toggle/safe', (req, res) => {
  const toggleName = req.query.name;
  if (toggleName !== '__proto__' && EDITABLE.includes(toggleName)) {
    // ok: vygl.javascript.property-injection.remote-property-write
    featureToggles[toggleName] = true;
  }
  // ok: vygl.javascript.property-injection.remote-property-write
  featureToggles['lastTouched'] = req.query.name;
  res.json(featureToggles);
});
