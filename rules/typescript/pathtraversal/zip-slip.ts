import * as fs from 'fs';
import * as path from 'path';
import * as tar from 'tar';
import * as AdmZip from 'adm-zip';
import * as unzipper from 'unzipper';

const EXTRACT_DIR = '/tmp/extracted';

// --- node-tar: entry.path used in writeFile (Zip Slip) ---
function extractTar(tarPath: string) {
  tar.t({
    file: tarPath,
    onentry: (entry: any) => {
      const entryPath = entry.path;
      // ruleid: vygl.typescript.pathtraversal.zip-slip
      fs.writeFileSync(path.join(EXTRACT_DIR, entryPath), '');
    }
  });
}

// --- node-tar: entry.header.path used in createWriteStream ---
function extractTar2(tarPath: string) {
  tar.t({
    file: tarPath,
    onentry: (entry: any) => {
      const entryPath = entry.header.path;
      // ruleid: vygl.typescript.pathtraversal.zip-slip
      const ws = fs.createWriteStream(path.join(EXTRACT_DIR, entryPath));
    }
  });
}

// --- adm-zip: entryName used in mkdir + readFile ---
function extractZip(zipPath: string) {
  const zip = new AdmZip(zipPath);
  zip.getEntries().forEach((entry: any) => {
    const entryName = entry.entryName;
    // ruleid: vygl.typescript.pathtraversal.zip-slip
    fs.mkdirSync(path.join(EXTRACT_DIR, entryName), { recursive: true });
  });
}

// --- entry.name used in writeFile ---
function extractZip2(zipPath: string) {
  const zip = new AdmZip(zipPath);
  zip.getEntries().forEach((entry: any) => {
    const name = entry.name;
    // ruleid: vygl.typescript.pathtraversal.zip-slip
    fs.writeFile(path.join(EXTRACT_DIR, name), entry.getData(), () => {});
  });
}

// --- unzipper: entry.props.path used in writeFile ---
function extractUnzipper(zipPath: string) {
  fs.createReadStream(zipPath)
    .pipe(unzipper.Parse())
    .on('entry', (entry: any) => {
      const filePath = entry.props.path;
      // ruleid: vygl.typescript.pathtraversal.zip-slip
      entry.pipe(fs.createWriteStream(path.join(EXTRACT_DIR, filePath)));
    });
}

// --- multer upload originalname used as extraction path ---
export function saveUpload(req: any, res: any) {
  const name = req.file.originalname;
  // ruleid: vygl.typescript.pathtraversal.zip-slip
  fs.writeFileSync(path.join(EXTRACT_DIR, name), req.file.buffer);
  res.json({ ok: true });
}

// --- safe: path.basename strips directory components ---
function safeExtract(tarPath: string) {
  tar.t({
    file: tarPath,
    onentry: (entry: any) => {
      const safeName = path.basename(entry.path);
      // ok: vygl.typescript.pathtraversal.zip-slip
      fs.writeFileSync(safeName, '');
    }
  });
}

// --- safe: .path on a non-entry object (the old unanchored $ENTRY.path
// matched any receiver, e.g. Express route definitions) ---
export function mountRoute(route: { path: string }) {
  // ok: vygl.typescript.pathtraversal.zip-slip
  fs.createReadStream(path.join('/srv/handlers', route.path));
}

// --- safe: .originalname on a non-request receiver ---
export function auditUpload(uploadRecord: { file: { originalname: string } }) {
  // ok: vygl.typescript.pathtraversal.zip-slip
  fs.writeFileSync(path.join(EXTRACT_DIR, uploadRecord.file.originalname), '');
}

// --- containment guard: resolve each entry and prefix-check it against the extraction root ---
function extractTarGuarded(tarPath: string) {
  tar.t({
    file: tarPath,
    onentry: (entry: any) => {
      // ok: vygl.typescript.pathtraversal.zip-slip
      const dest = path.resolve(EXTRACT_DIR, entry.path);
      if (!dest.startsWith(EXTRACT_DIR + path.sep)) {
        throw new Error('entry escapes extraction directory');
      }
      // ok: vygl.typescript.pathtraversal.zip-slip
      fs.writeFileSync(dest, '');
    }
  });
}

// A prefix check that does not stop extraction is not a guard.
function extractTarLoggedOnly(tarPath: string) {
  tar.t({
    file: tarPath,
    onentry: (entry: any) => {
      // ruleid: vygl.typescript.pathtraversal.zip-slip
      const dest = path.resolve(EXTRACT_DIR, entry.path);
      if (!dest.startsWith(EXTRACT_DIR)) {
        console.warn('suspicious entry', dest);
      }
      // ruleid: vygl.typescript.pathtraversal.zip-slip
      fs.writeFileSync(dest, '');
    }
  });
}

// A positive prefix test (skip macOS metadata entries) is not a containment check.
function extractTarSkipMetadata(tarPath: string) {
  tar.t({
    file: tarPath,
    onentry: (entry: any) => {
      // ruleid: vygl.typescript.pathtraversal.zip-slip
      const dest = path.resolve(EXTRACT_DIR, entry.path);
      if (dest.startsWith('__MACOSX')) {
        return;
      }
      // ruleid: vygl.typescript.pathtraversal.zip-slip
      fs.writeFileSync(dest, '');
    }
  });
}

// A prefix test on the raw entry name is not containment: `data/../../etc/cron.d/x`.
function extractZipRawPrefix(zipPath: string) {
  const zip = new AdmZip(zipPath);
  zip.getEntries().forEach((entry: any) => {
    const name = entry.entryName;
    if (!name.startsWith('data/')) return;
    // ruleid: vygl.typescript.pathtraversal.zip-slip
    fs.writeFileSync(path.join(EXTRACT_DIR, name), entry.getData());
  });
}

// Check-then-normalise: the prefix test ran on the raw entry name and the
// canonicalisation came afterwards (`data/../../etc/cron.d/x` passes the test).
function extractZipCheckThenNormalise(zipPath: string) {
  const zip = new AdmZip(zipPath);
  zip.getEntries().forEach((entry: any) => {
    let name = entry.entryName;
    if (!name.startsWith('data/')) return;
    name = path.normalize(name);
    // ruleid: vygl.typescript.pathtraversal.zip-slip
    fs.writeFileSync(path.join(EXTRACT_DIR, name), entry.getData());
  });
}

// Safe twin: canonicalise first, then test the canonical path.
function extractZipNormaliseThenCheck(zipPath: string) {
  const zip = new AdmZip(zipPath);
  zip.getEntries().forEach((entry: any) => {
    let dest = entry.entryName;
    dest = path.resolve(EXTRACT_DIR, dest);
    if (!dest.startsWith(EXTRACT_DIR + path.sep)) return;
    // ok: vygl.typescript.pathtraversal.zip-slip
    fs.writeFileSync(dest, entry.getData());
  });
}

// Entry names containing `..` are rejected before the join: contained.
function extractZipDotDotRejected(zipPath: string) {
  const zip = new AdmZip(zipPath);
  zip.getEntries().forEach((entry: any) => {
    const name = entry.entryName;
    if (name.includes('..')) return;
    // ok: vygl.typescript.pathtraversal.zip-slip
    fs.mkdirSync(path.join(EXTRACT_DIR, name), { recursive: true });
  });
}

// A `..` test on the *joined* path is not a guard: path.join/resolve have already
// collapsed the `..` segments, so the check can never fire.
function extractTarDotdotAfterJoin(tarPath: string) {
  tar.t({
    file: tarPath,
    onentry: (entry: any) => {
      // ruleid: vygl.typescript.pathtraversal.zip-slip
      const joined = path.join(EXTRACT_DIR, entry.path);
      if (joined.includes('..')) {
        throw new Error('bad entry');
      }
      entry.pipe(openSink(joined));
    }
  });
}

// A filesystem-only method name is a sink on any receiver (injected / wrapped fs);
// an ambiguous one (`.open`) is not.
declare const storage: any;
function extractTarWrappedFs(tarPath: string) {
  tar.t({
    file: tarPath,
    onentry: (entry: any) => {
      // ruleid: vygl.typescript.pathtraversal.zip-slip
      storage.writeFileSync(entry.path, '');
      // ok: vygl.typescript.pathtraversal.zip-slip
      storage.open(entry.path);
    }
  });
}
