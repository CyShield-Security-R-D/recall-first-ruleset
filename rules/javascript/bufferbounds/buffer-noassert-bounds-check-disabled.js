// Binary frame codec for a telemetry gateway.
function encodeFrame(sensorId, reading, slot) {
  const frame = Buffer.alloc(16);
  // ruleid: vygl.javascript.bufferbounds.buffer-noassert-bounds-check-disabled
  frame.writeUInt16BE(sensorId, slot, true);
  // ruleid: vygl.javascript.bufferbounds.buffer-noassert-bounds-check-disabled
  frame.writeDoubleLE(reading, slot + 2, true);
  return frame;
}

function decodeFrame(frame, cursor) {
  // ruleid: vygl.javascript.bufferbounds.buffer-noassert-bounds-check-disabled
  const sensorId = frame.readInt32LE(cursor, true);
  // ruleid: vygl.javascript.bufferbounds.buffer-noassert-bounds-check-disabled
  const temperature = frame.readFloatBE(cursor + 4, true);
  return { sensorId, temperature };
}

function decodeFrameChecked(frame, cursor) {
  if (cursor + 8 > frame.length) {
    throw new RangeError('frame truncated');
  }
  // ok: vygl.javascript.bufferbounds.buffer-noassert-bounds-check-disabled
  const sensorId = frame.readInt32LE(cursor);
  // ok: vygl.javascript.bufferbounds.buffer-noassert-bounds-check-disabled
  const temperature = frame.readFloatBE(cursor + 4, false);
  // ok: vygl.javascript.bufferbounds.buffer-noassert-bounds-check-disabled
  const label = frame.toString('utf8', cursor + 8, true);
  // ok: vygl.javascript.bufferbounds.buffer-noassert-bounds-check-disabled
  settings.writeFlag('verbose', true);
  return { sensorId, temperature, label };
}
