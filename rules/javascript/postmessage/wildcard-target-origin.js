const DASHBOARD_ORIGIN = 'https://dashboard.example.org';
const previewFrame = document.getElementById('preview');

function publishSession(sessionToken) {
  // ruleid: vygl.javascript.postmessage.wildcard-target-origin
  window.parent.postMessage({ kind: 'session', sessionToken }, '*');
}

function pushDraft(draft) {
  // ruleid: vygl.javascript.postmessage.wildcard-target-origin
  previewFrame.contentWindow.postMessage(JSON.stringify(draft), "*");
}

function handOverCanvas(popup, offscreen) {
  // ruleid: vygl.javascript.postmessage.wildcard-target-origin
  popup.postMessage({ kind: 'canvas', offscreen }, '*', [offscreen]);
}

function publishSessionScoped(sessionToken) {
  // ok: vygl.javascript.postmessage.wildcard-target-origin
  window.parent.postMessage({ kind: 'session', sessionToken }, DASHBOARD_ORIGIN);
}

function pushDraftScoped(draft) {
  // ok: vygl.javascript.postmessage.wildcard-target-origin
  previewFrame.contentWindow.postMessage(JSON.stringify(draft), 'https://preview.example.org');
  // ok: vygl.javascript.postmessage.wildcard-target-origin
  previewFrame.contentWindow.postMessage(draft, window.location.origin, []);
}

function notifyWorker(worker, job) {
  // ok: vygl.javascript.postmessage.wildcard-target-origin
  worker.postMessage({ job, pattern: '*' });
}
