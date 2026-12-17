function showOrderRow(tableBody, order) {
  // ruleid: vygl.javascript.xss.raw-html-join
  tableBody.innerHTML = ['<tr><td>', order.reference, '</td><td>', order.total, '</td></tr>'].join('');
}

function appendTag(listEl, tagName) {
  // ruleid: vygl.javascript.xss.raw-html-join
  $(listEl).append(['<span class="tag">', tagName, '</span>'].join(''));
}

function buildTooltip(hint) {
  // ruleid: vygl.javascript.xss.raw-html-join
  return jQuery(['<div class="tooltip">', hint.body, '</div>'].join('\n'));
}

function swapHeading(headingEl, title) {
  // ruleid: vygl.javascript.xss.raw-html-join
  headingEl.outerHTML = ['<h2>', title, '</h2>'].join('');
}

function showEmptyState(tableBody) {
  // ok: vygl.javascript.xss.raw-html-join
  tableBody.innerHTML = ['<tr>', '<td colspan="2">No orders yet</td>', '</tr>'].join('');
}

function showOrderSummary(summaryEl, order) {
  // ok: vygl.javascript.xss.raw-html-join
  summaryEl.textContent = ['Order', order.reference, 'totals', order.total].join(' ');
  // ok: vygl.javascript.xss.raw-html-join
  summaryEl.title = ['<', order.reference, '>'].join('');
  // ok: vygl.javascript.xss.raw-html-join
  $(summaryEl).append([order.reference, order.total].join(' / '));
}
