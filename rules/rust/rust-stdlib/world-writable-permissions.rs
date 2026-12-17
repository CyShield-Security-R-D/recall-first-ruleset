use std::fs::{self, Permissions};
use std::os::unix::fs::PermissionsExt;

// World-writable secret file (0o666).
fn write_secret(path: &str) {
    // ruleid: vygl.rust.rust-stdlib.world-writable-permissions
    let perms = Permissions::from_mode(0o666);
    fs::set_permissions(path, perms).unwrap();
}

// chmod 777 on a directory.
fn open_dir(path: &str) {
    let mut perms = fs::metadata(path).unwrap().permissions();
    // ruleid: vygl.rust.rust-stdlib.world-writable-permissions
    perms.set_mode(0o777);
    fs::set_permissions(path, perms).unwrap();
}

// 0o757 still grants other-write.
fn loose(path: &str) {
    // ruleid: vygl.rust.rust-stdlib.world-writable-permissions
    let perms = Permissions::from_mode(0o757);
    fs::set_permissions(path, perms).unwrap();
}

// safe: owner-only secret (0o600).
fn write_secret_safe(path: &str) {
    let perms = Permissions::from_mode(0o600);
    // ok: vygl.rust.rust-stdlib.world-writable-permissions
    fs::set_permissions(path, perms).unwrap();
}

// safe: standard shared read-only file (0o644).
fn write_shared(path: &str) {
    // ok: vygl.rust.rust-stdlib.world-writable-permissions
    let perms = Permissions::from_mode(0o644);
    fs::set_permissions(path, perms).unwrap();
}
