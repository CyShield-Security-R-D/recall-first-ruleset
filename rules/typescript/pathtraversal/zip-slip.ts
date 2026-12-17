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
