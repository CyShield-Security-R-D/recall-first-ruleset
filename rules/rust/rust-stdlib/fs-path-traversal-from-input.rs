use std::env;
use std::fs::{self, File, OpenOptions};
use std::path::{Path, PathBuf};

// User-supplied filename read directly off a CLI argument.
fn cat_file() -> String {
    let name = env::args().nth(1).unwrap();
    let path = format!("/srv/data/{}", name);
    // ruleid: vygl.rust.rust-stdlib.fs-path-traversal-from-input
    fs::read_to_string(path).unwrap()
}

// Output path from an env var, used to write a file.
fn export_report(body: &str) {
    let out = std::env::var("REPORT_PATH").unwrap();
    // ruleid: vygl.rust.rust-stdlib.fs-path-traversal-from-input
    fs::write(out, body).unwrap();
}

// Open a handle on an attacker-controlled path.
fn open_handle() {
    let p = env::args().nth(2).unwrap();
    // ruleid: vygl.rust.rust-stdlib.fs-path-traversal-from-input
    let _f = std::fs::File::open(p).unwrap();
}

// File::create with tainted path.
fn create_handle() {
    let p = env::var("OUT").unwrap();
    // ruleid: vygl.rust.rust-stdlib.fs-path-traversal-from-input
    let _f = File::create(&p).unwrap();
}

// OpenOptions builder terminating in .open() on a tainted path.
fn open_opts() {
    let p = env::args().nth(1).unwrap();
    // ruleid: vygl.rust.rust-stdlib.fs-path-traversal-from-input
    let _f = OpenOptions::new().read(true).write(true).open(&p).unwrap();
}

// Recursive delete on a tainted path — destructive traversal.
fn purge() {
    let p = env::var("TARGET_DIR").unwrap();
    // ruleid: vygl.rust.rust-stdlib.fs-path-traversal-from-input
    fs::remove_dir_all(&p).unwrap();
}

// fs::copy where the source is attacker-controlled.
fn copy_in() {
    let src = env::args().nth(1).unwrap();
    // ruleid: vygl.rust.rust-stdlib.fs-path-traversal-from-input
    fs::copy(&src, "/srv/backup/copy.bin").unwrap();
}

// fs::rename where the destination is attacker-controlled.
fn move_out() {
    let dst = env::var("DEST").unwrap();
    // ruleid: vygl.rust.rust-stdlib.fs-path-traversal-from-input
    fs::rename("/srv/data/tmp", &dst).unwrap();
}

// read_dir on a tainted path enumerates arbitrary directories.
fn list_dir() {
    let d = env::args().nth(1).unwrap();
    // ruleid: vygl.rust.rust-stdlib.fs-path-traversal-from-input
    let _ = fs::read_dir(&d).unwrap();
}

// create_dir_all on a tainted path.
fn make_dir() {
    let d = env::var("WORKDIR").unwrap();
    // ruleid: vygl.rust.rust-stdlib.fs-path-traversal-from-input
    fs::create_dir_all(&d).unwrap();
}

// hard_link target controlled by the attacker.
fn link_it() {
    let target = env::args().nth(1).unwrap();
    // ruleid: vygl.rust.rust-stdlib.fs-path-traversal-from-input
    fs::hard_link("/srv/data/orig", &target).unwrap();
}

// metadata probe / file existence oracle on a tainted path.
fn stat_it() {
    let p = env::var("PROBE").unwrap();
    // ruleid: vygl.rust.rust-stdlib.fs-path-traversal-from-input
    let _ = fs::metadata(&p);
}

// tokio async read on a tainted path.
async fn read_async() {
    let p = std::env::var("ASSET").unwrap();
    // ruleid: vygl.rust.rust-stdlib.fs-path-traversal-from-input
    let _ = tokio::fs::read(&p).await.unwrap();
}

// tokio File::open on a tainted path.
async fn open_async() {
    let p = env::args().nth(1).unwrap();
    // ruleid: vygl.rust.rust-stdlib.fs-path-traversal-from-input
    let _ = tokio::fs::File::open(&p).await.unwrap();
}

// async_std write on a tainted path.
async fn write_async(body: &[u8]) {
    let p = env::var("OUT").unwrap();
    // ruleid: vygl.rust.rust-stdlib.fs-path-traversal-from-input
    async_std::fs::write(&p, body).await.unwrap();
}

// tainted path materialized through PathBuf::from then read.
fn via_pathbuf() {
    let raw = env::args().nth(1).unwrap();
    // ruleid: vygl.rust.rust-stdlib.fs-path-traversal-from-input
    let p = PathBuf::from(raw);
    // ruleid: vygl.rust.rust-stdlib.fs-path-traversal-from-input
    let _ = fs::read(&p).unwrap();
}

// safe: canonicalize and confine to a base directory before reading.
fn safe_read() -> std::io::Result<String> {
    let base = PathBuf::from("/srv/data");
    let name = env::args().nth(1).unwrap_or_default();
    let candidate = base.join(name);
    let resolved = candidate.canonicalize()?;
    if !resolved.starts_with(&base) {
        return Ok(String::new());
    }
    // ok: vygl.rust.rust-stdlib.fs-path-traversal-from-input
    fs::read_to_string(resolved)
}

// safe: fixed, constant path with no user influence.
fn read_config() -> String {
    // ok: vygl.rust.rust-stdlib.fs-path-traversal-from-input
    fs::read_to_string(Path::new("/etc/app/config.toml")).unwrap()
}

// safe: untrusted name run through sanitize_filename before use.
fn safe_sanitized() -> String {
    let raw = env::var("NAME").unwrap();
    let clean = sanitize_filename::sanitize(&raw);
    let p = Path::new("/srv/data").join(clean);
    // ok: vygl.rust.rust-stdlib.fs-path-traversal-from-input
    fs::read_to_string(p).unwrap()
}
