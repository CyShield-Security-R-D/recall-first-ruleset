use std::env;
use std::path::PathBuf;
use std::process::Command;

fn plugin_directory() -> PathBuf {
    // ruleid: vygl.rust.rust-stdlib.current-exe-security-decision
    let binary = std::env::current_exe().expect("no executable path");
    binary.parent().unwrap().join("plugins")
}

fn relaunch_elevated() -> std::io::Result<()> {
    // ruleid: vygl.rust.rust-stdlib.current-exe-security-decision
    let me = env::current_exe()?;
    Command::new("pkexec").arg(me).status().map(|_| ())
}

fn is_official_build() -> bool {
    use std::env::current_exe;
    // ruleid: vygl.rust.rust-stdlib.current-exe-security-decision
    match current_exe() {
        Ok(p) => p.starts_with("/opt/acme/bin"),
        Err(_) => false,
    }
}

fn plugin_directory_fixed() -> PathBuf {
    // ok: vygl.rust.rust-stdlib.current-exe-security-decision
    PathBuf::from("/usr/lib/acme/plugins")
}

fn working_directory() -> std::io::Result<PathBuf> {
    // ok: vygl.rust.rust-stdlib.current-exe-security-decision
    env::current_dir()
}

fn configured_root() -> Option<PathBuf> {
    // ok: vygl.rust.rust-stdlib.current-exe-security-decision
    env::var_os("ACME_ROOT").map(PathBuf::from)
}
