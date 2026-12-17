const express = require('express');
const app = express();
const router = express.Router();
function auth(req, res, next) { next(); }

// MUST FIRE: handler is the immediate second argument
app.get('/a', (req, res) => {
  // ruleid: vygl.javascript.express.reflected-xss-res-send
  res.send(req.query.q);
});

// MUST FIRE: middleware sits between the path and the handler
app.get('/b', auth, (req, res) => {
  // ruleid: vygl.javascript.express.reflected-xss-res-send
  res.send(req.query.q);
});

// MUST FIRE: handler defined separately and passed by reference
function namedHandler(req, res) {
  // ruleid: vygl.javascript.express.reflected-xss-res-send
  res.send(req.query.q);
}
app.get('/c', namedHandler);

// MUST FIRE: router, async handler
router.post('/d', async (req, res) => {
  // ruleid: vygl.javascript.express.reflected-xss-res-send
  res.send(req.body.name);
});

// MUST NOT FIRE: not an express response
function pipeToSocket(socket, payload) {
  // ok: vygl.javascript.express.reflected-xss-res-send
  socket.send(payload);
}
module.exports = { app, router, pipeToSocket };
