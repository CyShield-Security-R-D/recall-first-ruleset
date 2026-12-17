use std::env;
use std::process::Command;

// The binary to run is taken directly from a CLI argument.
fn exec_chosen_binary() {
    let prog = env::args().nth(1).unwrap();
    // ruleid: vygl.rust.rust-stdlib.command-program-from-input
    Command::new(prog).status().unwrap();
}

// Program path comes from an environment variable.
fn exec_from_env() {
    let tool = std::env::var("PLUGIN_BINARY").unwrap();
    // ruleid: vygl.rust.rust-stdlib.command-program-from-input
    std::process::Command::new(tool).arg("--run").output().unwrap();
}

// Program path comes from an environment variable, tokio async builder.
fn exec_from_env_tokio() {
    let tool = std::env::var("PLUGIN_BINARY").unwrap();
    // ruleid: vygl.rust.rust-stdlib.command-program-from-input
    tokio::process::Command::new(tool).arg("--run").spawn().unwrap();
}

// OsString CLI arg used as the program for an async-std command.
fn exec_from_args_os() {
    let raw = std::env::args_os().nth(1).unwrap();
    let prog = raw.to_string_lossy().into_owned();
    // ruleid: vygl.rust.rust-stdlib.command-program-from-input
    async_std::process::Command::new(prog).status();
}

// Program chosen from input passed to the subprocess crate's Exec::cmd.
fn exec_subprocess(prog_input: String) {
    let prog = std::env::var("RUNNER").unwrap_or(prog_input);
    // ruleid: vygl.rust.rust-stdlib.command-program-from-input
    subprocess::Exec::cmd(prog).join().unwrap();
}

// Program chosen from input passed to duct::cmd.
fn exec_duct() {
    let prog = env::args().nth(1).unwrap();
    // ruleid: vygl.rust.rust-stdlib.command-program-from-input
    duct::cmd(prog, &["--help"]).run().unwrap();
}

// safe: fixed program name, user data only ever appears as a validated flag.
fn exec_fixed() {
    // ok: vygl.rust.rust-stdlib.command-program-from-input
    Command::new("/usr/bin/git").arg("status").output().unwrap();
}

// safe: choose binary from a hardcoded allowlist by matching the input.
fn exec_allowlisted() {
    let choice = env::args().nth(1).unwrap_or_default();
    let prog = match choice.as_str() {
        "build" => "/usr/bin/make",
        _ => "/bin/true",
    };
    // ok: vygl.rust.rust-stdlib.command-program-from-input
    Command::new(prog).status().unwrap();
}
