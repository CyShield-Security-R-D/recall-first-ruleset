const fs = require("fs");
const path = require("path");
const tar = require("tar");
const AdmZip = require("adm-zip");
const unzipper = require("unzipper");
const StreamZip = require("node-stream-zip");

const DEST = "/tmp/extract";

// --- tar: entry.path -> writeFileSync ---
tar.x({ file: "archive.tar" }).on("entry", (entry) => {
  const dest = path.join(DEST, entry.path);
  // ruleid: vygl.javascript.node-stdlib.zip-slip-path-traversal
  fs.writeFileSync(dest, "");
});

// --- tar: entry.header.path -> createWriteStream ---
tar.x({ file: "archive.tar" }).on("entry", (entry) => {
  const dest = path.join(DEST, entry.header.path);
  // ruleid: vygl.javascript.node-stdlib.zip-slip-path-traversal
  fs.createWriteStream(dest);
});

// --- adm-zip: entryName -> writeFile ---
const zip = new AdmZip("archive.zip");
zip.getEntries().forEach((entry) => {
  const dest = path.join(DEST, entry.entryName);
  // ruleid: vygl.javascript.node-stdlib.zip-slip-path-traversal
  fs.writeFile(dest, entry.getData(), () => {});
});

// --- adm-zip: extractEntryTo (first arg is tainted entry name) ---
const zip2 = new AdmZip("archive.zip");
zip2.getEntries().forEach((entry) => {
  // ruleid: vygl.javascript.node-stdlib.zip-slip-path-traversal
  zip2.extractEntryTo(entry.entryName, DEST);
});

// --- unzipper: entry.path -> createWriteStream ---
fs.createReadStream("archive.zip")
  .pipe(unzipper.Parse())
  .on("entry", (entry) => {
    const filePath = path.join(DEST, entry.path);
    // ruleid: vygl.javascript.node-stdlib.zip-slip-path-traversal
    fs.createWriteStream(filePath);
  });

// --- node-stream-zip: entry.name -> mkdirSync ---
const streamZip = new StreamZip({ file: "archive.zip" });
streamZip.on("entry", (entry) => {
  const dest = path.join(DEST, entry.name);
  // ruleid: vygl.javascript.node-stdlib.zip-slip-path-traversal
  fs.mkdirSync(dest, { recursive: true });
});

// --- adm-zip: fileName variant -> rename ---
zip.getEntries().forEach((entry) => {
  const dest = path.join(DEST, entry.fileName);
  // ruleid: vygl.javascript.node-stdlib.zip-slip-path-traversal
  fs.renameSync("/tmp/" + entry.fileName, dest);
});

// --- fs.promises.writeFile ---
tar.x({ file: "archive.tar" }).on("entry", async (entry) => {
  const dest = path.join(DEST, entry.path);
  // ruleid: vygl.javascript.node-stdlib.zip-slip-path-traversal
  await fs.promises.writeFile(dest, "");
});

// --- safe: path.basename strips directory components ---
zip.getEntries().forEach((entry) => {
  const safeName = path.basename(entry.entryName);
  // ok: vygl.javascript.node-stdlib.zip-slip-path-traversal
  fs.writeFileSync(path.join(DEST, safeName), entry.getData());
});

// --- safe: constant path ---
// ok: vygl.javascript.node-stdlib.zip-slip-path-traversal
fs.writeFileSync(path.join(DEST, "output.txt"), "data");

// --- source-shaped access on a NON-archive object, outside any entry iteration ---
const manifest = loadManifest();
// ok: vygl.javascript.node-stdlib.zip-slip-path-traversal
fs.writeFileSync(path.join(DEST, manifest.name), "");
