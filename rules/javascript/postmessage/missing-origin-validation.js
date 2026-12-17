const PARENT_APP = 'https://console.example.com';

// ruleid: vygl.javascript.postmessage.missing-origin-validation
window.addEventListener('message', (evt) => {
  const update = JSON.parse(evt.data);
  document.querySelector('#status').textContent = update.label;
});

// ruleid: vygl.javascript.postmessage.missing-origin-validation
self.addEventListener('message', function (incoming) {
  if (incoming.data.kind === 'theme') {
    applyTheme(incoming.data.palette);
  }
}, false);

// ruleid: vygl.javascript.postmessage.missing-origin-validation
window.addEventListener('message', note => {
  sessionStorage.setItem('draft', note.data);
});

// ok: vygl.javascript.postmessage.missing-origin-validation
window.addEventListener('message', (evt) => {
  if (evt.origin !== PARENT_APP) {
    return;
  }
  applyTheme(evt.data.palette);
});

// ok: vygl.javascript.postmessage.missing-origin-validation
window.addEventListener('message', function (incoming) {
  if (incoming.source !== window.parent) return;
  sessionStorage.setItem('draft', incoming.data);
});

// ok: vygl.javascript.postmessage.missing-origin-validation
window.addEventListener('resize', (evt) => {
  relayout(evt.target.innerWidth);
});
