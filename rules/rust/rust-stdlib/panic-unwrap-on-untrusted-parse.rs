use std::env;

// Parsing an env var with unwrap: bad input panics the process.
fn read_port() -> u16 {
    let raw = std::env::var("PORT").unwrap();
    // ruleid: vygl.rust.rust-stdlib.panic-unwrap-on-untrusted-parse
    raw.parse::<u16>().unwrap()
}

// CLI argument parsed with expect.
fn read_count() -> usize {
    let arg = env::args().nth(1).unwrap();
    // ruleid: vygl.rust.rust-stdlib.panic-unwrap-on-untrusted-parse
    arg.parse::<usize>().expect("invalid count")
}

// JSON body from an env-configured value, unwrapped.
fn read_json() -> serde_json::Value {
    let body = env::var("PAYLOAD").unwrap();
    // ruleid: vygl.rust.rust-stdlib.panic-unwrap-on-untrusted-parse
    serde_json::from_str(&body).unwrap()
}

// safe: handle the parse error and fall back to a default.
fn read_port_safe() -> u16 {
    let raw = std::env::var("PORT").unwrap_or_default();
    // ok: vygl.rust.rust-stdlib.panic-unwrap-on-untrusted-parse
    raw.parse::<u16>().unwrap_or(8080)
}

// safe: parsing a constant literal cannot be driven by an attacker.
fn read_const() -> u32 {
    // ok: vygl.rust.rust-stdlib.panic-unwrap-on-untrusted-parse
    "42".parse::<u32>().unwrap()
}
