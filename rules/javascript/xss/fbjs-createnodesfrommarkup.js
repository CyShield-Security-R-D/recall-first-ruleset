import createNodesFromMarkup from 'fbjs/lib/createNodesFromMarkup';
import DOMPurify from 'dompurify';

const fbjsDom = { createNodesFromMarkup };

export function renderToast(toast) {
  // ruleid: vygl.javascript.xss.fbjs-createnodesfrommarkup
  const [node] = createNodesFromMarkup('<div class="toast">' + toast.text + '</div>');
  document.body.appendChild(node);
}

export function renderChip(chip, onScript) {
  // ruleid: vygl.javascript.xss.fbjs-createnodesfrommarkup
  return fbjsDom.createNodesFromMarkup(`<span class="chip">${chip.caption}</span>`, onScript);
}

export function renderRaw(snippet) {
  // ruleid: vygl.javascript.xss.fbjs-createnodesfrommarkup
  return createNodesFromMarkup(snippet, () => {});
}

export function renderSpinner() {
  // ok: vygl.javascript.xss.fbjs-createnodesfrommarkup
  return createNodesFromMarkup('<div class="spinner" role="status"></div>');
}

export function renderToastClean(toast) {
  // ok: vygl.javascript.xss.fbjs-createnodesfrommarkup
  const nodes = createNodesFromMarkup(DOMPurify.sanitize('<div class="toast">' + toast.text + '</div>'));
  // ok: vygl.javascript.xss.fbjs-createnodesfrommarkup
  const again = fbjsDom.createNodesFromMarkup(DOMPurify.sanitize(toast.html), null);
  return nodes.concat(again);
}
