const commands = {
  mute(arg) { player.volume = 0; },
  seek(arg) { player.currentTime = Number(arg); },
};

socket.addEventListener('message', (evt) => {
  const packet = JSON.parse(evt.data);
  // ruleid: vygl.javascript.code-injection.unsafe-dynamic-method-call
  commands[packet.command](packet.argument);
});

function relayToPage(rawText) {
  const envelope = JSON.parse(rawText);
  // ruleid: vygl.javascript.code-injection.unsafe-dynamic-method-call
  globalThis[envelope.target](envelope.value);
}

function relayInTwoSteps(rawText) {
  const envelope = JSON.parse(rawText);
  // ruleid: vygl.javascript.code-injection.unsafe-dynamic-method-call
  const action = commands[envelope.op];
  console.debug('dispatching', envelope.op);
  action(envelope.value);
}

function relayGuarded(rawText) {
  const envelope = JSON.parse(rawText);
  if (Object.prototype.hasOwnProperty.call(commands, envelope.op)) {
    // ok: vygl.javascript.code-injection.unsafe-dynamic-method-call
    commands[envelope.op](envelope.value);
  }
}

function relayFixed(rawText) {
  const envelope = JSON.parse(rawText);
  // ok: vygl.javascript.code-injection.unsafe-dynamic-method-call
  commands['seek'](envelope.value);
  // ok: vygl.javascript.code-injection.unsafe-dynamic-method-call
  pipeline[0](envelope.value);
  switch (envelope.op) {
    case 'mute':
      // ok: vygl.javascript.code-injection.unsafe-dynamic-method-call
      commands.mute(envelope.value);
      break;
  }
}
