use std::env;
use std::io::{self, BufRead, Read};
use std::process::Command;

// Attacker-controlled CLI arg run through `sh -c`.
fn run_from_arg() {
    let user = env::args().nth(1).unwrap();
    // ruleid: vygl.rust.rust-stdlib.command-injection-shell
    Command::new("sh").arg("-c").arg(user).output().unwrap();
}

// Environment variable interpolated into a bash command line.
fn run_from_env() {
    let host = std::env::var("TARGET_HOST").unwrap();
    let cmd = format!("ping -c 1 {}", host);
    // ruleid: vygl.rust.rust-stdlib.command-injection-shell
    Command::new("bash").arg("-c").arg(cmd).status().unwrap();
}

// Env var piped straight into cmd /C on Windows.
fn run_from_env_cmd() {
    let payload = std::env::var("PAYLOAD").unwrap();
    // ruleid: vygl.rust.rust-stdlib.command-injection-shell
    Command::new("cmd").arg("/C").arg(payload).spawn().unwrap();
}

// CLI arg shoved into a shell via the args() builder.
fn run_from_args_vec() {
    let buf = env::args().nth(2).unwrap();
    // ruleid: vygl.rust.rust-stdlib.command-injection-shell
    Command::new("sh").args(["-c", &buf]).output().unwrap();
}

// zsh -c with tainted CLI arg.
fn run_from_zsh() {
    let user = env::args().nth(1).unwrap();
    // ruleid: vygl.rust.rust-stdlib.command-injection-shell
    Command::new("zsh").arg("-c").arg(user).output().unwrap();
}

// OsString CLI arg (args_os) through dash.
fn run_from_args_os() {
    let raw = std::env::args_os().nth(1).unwrap();
    let user = raw.to_string_lossy().into_owned();
    // ruleid: vygl.rust.rust-stdlib.command-injection-shell
    Command::new("dash").arg("-c").arg(user).status().unwrap();
}

// var_os env source through powershell.
fn run_from_var_os() {
    let payload = std::env::var_os("PS_CMD").unwrap();
    let s = payload.to_string_lossy().into_owned();
    // ruleid: vygl.rust.rust-stdlib.command-injection-shell
    Command::new("powershell").arg("-Command").arg(s).output().unwrap();
}

// pwsh with tainted env.
fn run_from_pwsh() {
    let payload = std::env::var("PS_CMD").unwrap();
    // ruleid: vygl.rust.rust-stdlib.command-injection-shell
    Command::new("pwsh").arg("-Command").arg(payload).output().unwrap();
}

// stdin line read into a bash -c invocation.
fn run_from_stdin() {
    let line = io::stdin().lines().next().unwrap().unwrap();
    // ruleid: vygl.rust.rust-stdlib.command-injection-shell
    Command::new("bash").arg("-c").arg(line).status().unwrap();
}

// cmd.exe /C on Windows with tainted env.
fn run_from_cmd_exe() {
    let payload = std::env::var("PAYLOAD").unwrap();
    // ruleid: vygl.rust.rust-stdlib.command-injection-shell
    Command::new("cmd.exe").arg("/C").arg(payload).spawn().unwrap();
}

// safe: direct program invocation with a fixed constant argument, no taint.
fn safe_fixed() {
    // ok: vygl.rust.rust-stdlib.command-injection-shell
    Command::new("ls").arg("-la").output().unwrap();
}

// safe: only fixed constants reach the command; tainted name never flows in.
fn safe_direct_arg() {
    let _name = env::args().nth(1).unwrap_or_default();
    // ok: vygl.rust.rust-stdlib.command-injection-shell
    Command::new("id").arg("--user").status().unwrap();
}
