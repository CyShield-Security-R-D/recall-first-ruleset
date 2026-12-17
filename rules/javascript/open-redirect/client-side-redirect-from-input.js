function resumeAfterLogin() {
  const next = new URLSearchParams(window.location.search).get('next');
  // ruleid: vygl.javascript.open-redirect.client-side-redirect-from-input
  window.location.href = next;
}

function followHashLink() {
  const destination = decodeURIComponent(location.hash.slice(1));
  // ruleid: vygl.javascript.open-redirect.client-side-redirect-from-input
  location.assign(destination);
}

function openReceipt(receiptUrl) {
  // ruleid: vygl.javascript.open-redirect.client-side-redirect-from-input
  window.open(receiptUrl, '_blank');
}

function jumpToTenant(tenantBase) {
  // ruleid: vygl.javascript.open-redirect.client-side-redirect-from-input
  location.replace(`${tenantBase}/dashboard`);
}

function resumeAfterLoginChecked() {
  const next = new URLSearchParams(window.location.search).get('next');
  // ok: vygl.javascript.open-redirect.client-side-redirect-from-input
  window.location.href = validateRedirect(next);
}

function openInvoice(invoiceNumber) {
  // ok: vygl.javascript.open-redirect.client-side-redirect-from-input
  window.location.href = 'https://billing.example.com/invoices/' + invoiceNumber;
  // ok: vygl.javascript.open-redirect.client-side-redirect-from-input
  window.open(`https://billing.example.com/print/${invoiceNumber}`, '_blank');
}

function goHome() {
  // ok: vygl.javascript.open-redirect.client-side-redirect-from-input
  location.assign('/home');
}
