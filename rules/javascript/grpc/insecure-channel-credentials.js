const fs = require('fs');
const grpc = require('@grpc/grpc-js');
const { credentials, ServerCredentials } = require('@grpc/grpc-js');
const inventoryProto = loadProto('inventory.proto');

function connectInventory(endpoint) {
  // ruleid: vygl.javascript.grpc.insecure-channel-credentials
  return new inventoryProto.Stock(endpoint, grpc.credentials.createInsecure());
}

function connectPricing(endpoint) {
  // ruleid: vygl.javascript.grpc.insecure-channel-credentials
  const plain = credentials.createInsecure();
  return new inventoryProto.Pricing(endpoint, plain);
}

function serveInventory(rpcServer, done) {
  // ruleid: vygl.javascript.grpc.insecure-channel-credentials
  rpcServer.bindAsync('0.0.0.0:7443', grpc.ServerCredentials.createInsecure(), done);
}

function serveAudit(rpcServer, done) {
  // ruleid: vygl.javascript.grpc.insecure-channel-credentials
  rpcServer.bindAsync('0.0.0.0:7444', ServerCredentials.createInsecure(), done);
}

function connectInventoryTls(endpoint) {
  const rootCa = fs.readFileSync('/etc/inventory/ca.pem');
  // ok: vygl.javascript.grpc.insecure-channel-credentials
  return new inventoryProto.Stock(endpoint, grpc.credentials.createSsl(rootCa));
}

function serveInventoryTls(rpcServer, done) {
  const pair = { private_key: fs.readFileSync('/etc/inventory/tls.key'), cert_chain: fs.readFileSync('/etc/inventory/tls.crt') };
  // ok: vygl.javascript.grpc.insecure-channel-credentials
  rpcServer.bindAsync('0.0.0.0:7443', grpc.ServerCredentials.createSsl(null, [pair], true), done);
  // ok: vygl.javascript.grpc.insecure-channel-credentials
  const viaContext = credentials.createFromSecureContext(tlsContext());
  return viaContext;
}
