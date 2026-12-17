use std::env;
use std::fs::{self, File};
use std::io::Write;

fn spool_invoice(invoice_no: u32, body: &[u8]) -> std::io::Result<()> {
    // ruleid: vygl.rust.rust-stdlib.insecure-temp-dir
    let spool = std::env::temp_dir().join(format!("invoice-{}.pdf", invoice_no));
    File::create(spool)?.write_all(body)
}

fn scratch_area() -> std::io::Result<std::path::PathBuf> {
    // ruleid: vygl.rust.rust-stdlib.insecure-temp-dir
    let mut area = env::temp_dir();
    area.push("thumbnailer-cache");
    fs::create_dir_all(&area)?;
    Ok(area)
}

fn spool_invoice_safely(body: &[u8]) -> std::io::Result<tempfile::NamedTempFile> {
    // ok: vygl.rust.rust-stdlib.insecure-temp-dir
    let mut handle = tempfile::NamedTempFile::new()?;
    handle.write_all(body)?;
    Ok(handle)
}

fn scratch_area_safely() -> std::io::Result<tempfile::TempDir> {
    // ok: vygl.rust.rust-stdlib.insecure-temp-dir
    tempfile::Builder::new().prefix("thumbs-").tempdir()
}

fn cache_home() -> Option<std::ffi::OsString> {
    // ok: vygl.rust.rust-stdlib.insecure-temp-dir
    env::var_os("XDG_CACHE_HOME")
}
