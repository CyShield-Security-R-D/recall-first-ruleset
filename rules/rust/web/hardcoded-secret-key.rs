use jsonwebtoken::{DecodingKey, EncodingKey};

fn signing_key() -> EncodingKey {
    // ruleid: vygl.rust.web.hardcoded-secret-key
    EncodingKey::from_secret("super-secret-key-1234".as_ref())
}

fn verify_key() -> DecodingKey {
    // ruleid: vygl.rust.web.hardcoded-secret-key
    DecodingKey::from_secret(b"super-secret-key-1234")
}

fn key_from_env() -> EncodingKey {
    let secret = std::env::var("JWT_SECRET").expect("JWT_SECRET must be set");
    // ok: vygl.rust.web.hardcoded-secret-key
    EncodingKey::from_secret(secret.as_ref())
}
