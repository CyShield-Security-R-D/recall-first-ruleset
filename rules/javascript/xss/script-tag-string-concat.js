function inlineBootstrap(pageState) {
  // ruleid: vygl.javascript.xss.script-tag-string-concat
  return '<script>window.__STATE__ = ' + pageState + ';</script>';
}

function trackerSnippet(siteId) {
  // ruleid: vygl.javascript.xss.script-tag-string-concat
  const opening = '<script type="text/javascript">' + buildTrackerBody(siteId);
  return opening;
}

function closeSnippet(bodyText) {
  // ruleid: vygl.javascript.xss.script-tag-string-concat
  return bodyText + '</script>';
}

function staticLoader() {
  // ok: vygl.javascript.xss.script-tag-string-concat
  return '<script src="/static/loader.js">' + '</script>';
}

function wrapParagraph(copy) {
  // ok: vygl.javascript.xss.script-tag-string-concat
  return '<p class="lead">' + copy + '</p>';
}

function describeTag(count) {
  // ok: vygl.javascript.xss.script-tag-string-concat
  return 'script blocks found: ' + count;
}
