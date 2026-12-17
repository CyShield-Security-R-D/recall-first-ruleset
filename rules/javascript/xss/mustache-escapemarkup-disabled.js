const Mustache = require('mustache');
const renderer = buildRenderer(Mustache);

function configureNewsletterRenderer(settings) {
  // ruleid: vygl.javascript.xss.mustache-escapemarkup-disabled
  renderer.escapeMarkup = false;
  // ruleid: vygl.javascript.xss.mustache-escapemarkup-disabled
  settings.templating.escapeMarkup = null;
  return renderer;
}

function configureLegacyRenderer(engine) {
  // ruleid: vygl.javascript.xss.mustache-escapemarkup-disabled
  Mustache.escape = false;
  // ruleid: vygl.javascript.xss.mustache-escapemarkup-disabled
  engine.Mustache.escape = false;
}

function configureDefaultRenderer(settings) {
  // ok: vygl.javascript.xss.mustache-escapemarkup-disabled
  renderer.escapeMarkup = true;
  // ok: vygl.javascript.xss.mustache-escapemarkup-disabled
  settings.templating.escapeMarkup = settings.strictOutput;
  // ok: vygl.javascript.xss.mustache-escapemarkup-disabled
  settings.templating.cacheTemplates = false;
  return renderer;
}

function renderWelcome(recipient) {
  // ok: vygl.javascript.xss.mustache-escapemarkup-disabled
  return Mustache.render('<h1>Hi {{name}}</h1>', { name: recipient.name });
}
