use std::env;
use std::fs;
use serde::Deserialize;

#[derive(Deserialize)]
struct Config {
    name: String,
}

// YAML config whose path is attacker-controlled, parsed without limits.
fn load_yaml() -> Config {
    let path = env::args().nth(1).unwrap();
    let text = fs::read_to_string(path).unwrap();
    // ruleid: vygl.rust.rust-stdlib.untrusted-deserialization
    serde_yaml::from_str(&text).unwrap()
}

// bincode blob read from a file chosen via env var.
fn load_state() -> Config {
    let path = std::env::var("STATE_FILE").unwrap();
    let bytes = fs::read(path).unwrap();
    // ruleid: vygl.rust.rust-stdlib.untrusted-deserialization
    bincode::deserialize(&bytes).unwrap()
}

// MessagePack from a user-specified file.
fn load_msgpack() -> Config {
    let bytes = std::fs::read("/var/in.msgpack").unwrap();
    // ruleid: vygl.rust.rust-stdlib.untrusted-deserialization
    rmp_serde::from_slice(&bytes).unwrap()
}

// safe: deserialize a hardcoded, in-binary constant string.
fn load_default() -> Config {
    let text = "name: default";
    // ok: vygl.rust.rust-stdlib.untrusted-deserialization
    serde_yaml::from_str(text).unwrap()
}
