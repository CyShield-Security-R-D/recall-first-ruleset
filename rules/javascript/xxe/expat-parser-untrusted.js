const expat = require('node-expat');
const { readFile } = require('fs/promises');

async function indexSitemap(sitemapPath) {
  const sax = new expat.Parser('UTF-8');
  const text = await readFile(sitemapPath, 'utf8');
  // ruleid: vygl.javascript.xxe.expat-parser-untrusted
  return sax.parse(text);
}

function consumeUpload(uploadStream) {
  const sax = new expat.Parser('UTF-8');
  uploadStream.on('data', (piece) => {
    // ruleid: vygl.javascript.xxe.expat-parser-untrusted
    sax.write(piece);
  });
}

function selfTest() {
  const sax = new expat.Parser('UTF-8');
  // ok: vygl.javascript.xxe.expat-parser-untrusted
  return sax.parse('<ping><at>now</at></ping>');
}

function finishUpload(uploadStream) {
  const sax = new expat.Parser('UTF-8');
  // ok: vygl.javascript.xxe.expat-parser-untrusted
  sax.write('</upload>');
  // ok: vygl.javascript.xxe.expat-parser-untrusted
  sax.end();
}

function readManifest(manifestText) {
  // ok: vygl.javascript.xxe.expat-parser-untrusted
  return JSON.parse(manifestText);
}
