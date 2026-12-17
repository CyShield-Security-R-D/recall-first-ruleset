use std::fs::{self, File, OpenOptions};
use std::path::{Path, PathBuf};

// Zip entry name joined onto the output dir without containment check.
fn extract_zip(entry: &zip::read::ZipFile, outdir: &Path) {
    let name = entry.name();
    // ruleid: vygl.rust.rust-stdlib.zip-slip-extraction
    let dest = outdir.join(name);
    // ruleid: vygl.rust.rust-stdlib.zip-slip-extraction
    let _ = File::create(&dest);
}

// tar entry path joined onto a base directory.
fn extract_tar(entry: &tar::Entry<std::fs::File>) {
    let entry_path = entry.path().unwrap();
    // ruleid: vygl.rust.rust-stdlib.zip-slip-extraction
    let dst = Path::new("/srv/unpack").join(entry_path);
    // ruleid: vygl.rust.rust-stdlib.zip-slip-extraction
    let _ = File::create(dst);
}

// mangled_name still allows traversal on some platforms.
fn extract_legacy(entry: &zip::read::ZipFile, outdir: &PathBuf) {
    let name = entry.mangled_name();
    // ruleid: vygl.rust.rust-stdlib.zip-slip-extraction
    let dest = outdir.join(name);
    // ruleid: vygl.rust.rust-stdlib.zip-slip-extraction
    let _ = File::create(dest);
}

// PathBuf::from directly on a tainted entry name.
fn extract_pathbuf(entry: &zip::read::ZipFile) {
    let name = entry.name();
    // ruleid: vygl.rust.rust-stdlib.zip-slip-extraction
    let dest = PathBuf::from(name);
    // ruleid: vygl.rust.rust-stdlib.zip-slip-extraction
    fs::write(&dest, b"x").unwrap();
}

// fs::write straight to a joined tainted path.
fn extract_write(entry: &zip::read::ZipFile, outdir: &Path, body: &[u8]) {
    let name = entry.name();
    // ruleid: vygl.rust.rust-stdlib.zip-slip-extraction
    let dest = outdir.join(name);
    // ruleid: vygl.rust.rust-stdlib.zip-slip-extraction
    fs::write(&dest, body).unwrap();
}

// create_dir_all on a tainted directory path from the archive.
fn extract_mkdir(entry: &tar::Entry<std::fs::File>, outdir: &Path) {
    let p = entry.path().unwrap();
    // ruleid: vygl.rust.rust-stdlib.zip-slip-extraction
    let dest = outdir.join(p);
    // ruleid: vygl.rust.rust-stdlib.zip-slip-extraction
    fs::create_dir_all(&dest).unwrap();
}

// symlink whose link path comes from the archive header.
fn extract_symlink(entry: &tar::Entry<std::fs::File>, outdir: &Path) {
    let link = entry.header().link_name().unwrap().unwrap();
    // ruleid: vygl.rust.rust-stdlib.zip-slip-extraction
    let dest = outdir.join(link);
    // ruleid: vygl.rust.rust-stdlib.zip-slip-extraction
    std::os::unix::fs::symlink("/srv/data/orig", &dest).unwrap();
}

// OpenOptions terminating in .open() on the tainted destination.
fn extract_openopts(entry: &zip::read::ZipFile, outdir: &Path) {
    let name = entry.name();
    // ruleid: vygl.rust.rust-stdlib.zip-slip-extraction
    let dest = outdir.join(name);
    // ruleid: vygl.rust.rust-stdlib.zip-slip-extraction
    let _ = OpenOptions::new().write(true).create(true).open(&dest);
}

// tokio async create on the tainted destination.
async fn extract_async(entry: &zip::read::ZipFile, outdir: &Path) {
    let name = entry.name();
    // ruleid: vygl.rust.rust-stdlib.zip-slip-extraction
    let dest = outdir.join(name);
    // ruleid: vygl.rust.rust-stdlib.zip-slip-extraction
    let _ = tokio::fs::File::create(&dest).await;
}

// safe: use enclosed_name(), which strips traversal components.
fn extract_safe(entry: &zip::read::ZipFile, outdir: &Path) {
    let name = entry.enclosed_name().unwrap();
    // ok: vygl.rust.rust-stdlib.zip-slip-extraction
    let dest = outdir.join(name);
    let _ = File::create(dest);
}

// safe: fixed output filename, archive name ignored.
fn extract_fixed(body: &[u8]) {
    // ok: vygl.rust.rust-stdlib.zip-slip-extraction
    fs::write("/srv/unpack/payload.bin", body).unwrap();
}

// safe: `.name()` on a non-archive object is not a zip-slip source (the old
// unanchored `$ENTRY.name()` used to flag this).
fn copy_menu(menu: &Menu, outdir: &Path) {
    let name = menu.name();
    // ok: vygl.rust.rust-stdlib.zip-slip-extraction
    let dest = outdir.join(name);
    let _ = File::create(dest);
}
