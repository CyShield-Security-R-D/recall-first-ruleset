use std::env;

// Hardcoded API key literal.
// ruleid: vygl.rust.rust-stdlib.hardcoded-secret
const API_KEY: &str = "a1b2c3d4e5f6g7h8i9j0klmnop";

// Hardcoded password in a let binding.
fn connect() {
    // ruleid: vygl.rust.rust-stdlib.hardcoded-secret
    let db_password = "S3cr3t-Prod-Pa55!";
    let _ = db_password;
}

// Recognizable AWS access key id literal.
fn aws() {
    // ruleid: vygl.rust.rust-stdlib.hardcoded-secret
    let access = "AKIAIOSFODNN7EXAMPLE";
    let _ = access;
}

// Stripe live secret key pattern.
fn billing() {
    // ruleid: vygl.rust.rust-stdlib.hardcoded-secret
    let stripe_secret = "sk_live_4eC39HqLyjWDarjtT1zdp7dc";
    let _ = stripe_secret;
}

// safe: secret loaded from the environment at runtime.
fn secure_load() {
    // ok: vygl.rust.rust-stdlib.hardcoded-secret
    let api_key = std::env::var("API_KEY").unwrap();
    let _ = api_key;
}

// safe: obvious placeholder value, not a real credential.
fn template() {
    // ok: vygl.rust.rust-stdlib.hardcoded-secret
    let api_key = "your_api_key_here";
    let _ = api_key;
}
