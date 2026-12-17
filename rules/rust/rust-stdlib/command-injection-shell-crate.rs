use std::env;
use std::io::{self, BufRead};

// subprocess crate: CLI arg run through Exec::shell.
fn run_subprocess_arg() {
    let user = env::args().nth(1).unwrap();
    // ruleid: vygl.rust.rust-stdlib.command-injection-shell-crate
    subprocess::Exec::shell(user).join().unwrap();
}

// subprocess crate via imported Exec, env-sourced command string.
fn run_subprocess_env() {
    let cmd = std::env::var("CMD").unwrap();
    // ruleid: vygl.rust.rust-stdlib.command-injection-shell-crate
    Exec::shell(format!("echo {}", cmd)).capture().unwrap();
}

// duct_sh: env var passed to the sh() shell helper.
fn run_duct_sh() {
    let cmd = std::env::var("CMD").unwrap();
    // ruleid: vygl.rust.rust-stdlib.command-injection-shell-crate
    duct_sh::sh(cmd).run().unwrap();
}

// duct_sh: explicitly-dangerous helper with a tainted interpolation.
fn run_duct_sh_dangerous() {
    let target = env::args().nth(1).unwrap();
    // ruleid: vygl.rust.rust-stdlib.command-injection-shell-crate
    duct_sh::sh_dangerous(format!("ping {}", target)).run().unwrap();
}

// execute crate: stdin line passed to the shell() builder.
fn run_execute_shell() {
    let line = io::stdin().lines().next().unwrap().unwrap();
    // ruleid: vygl.rust.rust-stdlib.command-injection-shell-crate
    let _c = execute::shell(line);
}

// safe: command string is a fixed constant, no untrusted input involved.
fn run_fixed() {
    // ok: vygl.rust.rust-stdlib.command-injection-shell-crate
    subprocess::Exec::shell("uptime").join().unwrap();
}
