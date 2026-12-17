use std::env;
use std::io::BufRead;

// URL taken from a CLI argument and fetched directly.
fn fetch_arg() -> String {
    let url = env::args().nth(1).unwrap();
    // ruleid: vygl.rust.rust-stdlib.ssrf-url-from-input
    reqwest::blocking::get(url).unwrap().text().unwrap()
}

// Endpoint configured via env var, posted to with a client.
fn push_event(client: &reqwest::blocking::Client, body: String) {
    let endpoint = std::env::var("WEBHOOK_URL").unwrap();
    // ruleid: vygl.rust.rust-stdlib.ssrf-url-from-input
    let _ = client.post(endpoint).body(body).send();
}

// PUT verb from env-derived URL.
fn put_event(client: &reqwest::blocking::Client) {
    let endpoint = std::env::var("WEBHOOK_URL").unwrap();
    // ruleid: vygl.rust.rust-stdlib.ssrf-url-from-input
    let _ = client.put(endpoint).send();
}

// DELETE verb from env-derived URL.
fn delete_event(client: &reqwest::blocking::Client) {
    let endpoint = env::var("WEBHOOK_URL").unwrap();
    // ruleid: vygl.rust.rust-stdlib.ssrf-url-from-input
    let _ = client.delete(endpoint).send();
}

// ureq fetch of an attacker-influenced URL.
fn fetch_ureq() {
    let target = env::args().nth(2).unwrap();
    // ruleid: vygl.rust.rust-stdlib.ssrf-url-from-input
    let _ = ureq::get(&target).call();
}

// surf fetch from env var.
async fn fetch_surf() {
    let target = std::env::var("TARGET").unwrap();
    // ruleid: vygl.rust.rust-stdlib.ssrf-url-from-input
    let _ = surf::get(target).await;
}

// stdin-driven URL parsed then fetched.
fn fetch_stdin() {
    let line = std::io::stdin().lines().next().unwrap().unwrap();
    // ruleid: vygl.rust.rust-stdlib.ssrf-url-from-input
    let _ = reqwest::Url::parse(&line);
}

// safe: host validated against an allowlist before the request.
fn fetch_validated(client: &reqwest::blocking::Client) {
    let url = std::env::var("WEBHOOK_URL").unwrap();
    let url = validate_url(&url);
    // ok: vygl.rust.rust-stdlib.ssrf-url-from-input
    let _ = client.get(url).send();
}

// safe: constant, internal-only URL.
fn fetch_const() -> String {
    // ok: vygl.rust.rust-stdlib.ssrf-url-from-input
    reqwest::blocking::get("https://api.internal.example.com/health")
        .unwrap()
        .text()
        .unwrap()
}

fn validate_url(u: &str) -> String {
    u.to_string()
}
