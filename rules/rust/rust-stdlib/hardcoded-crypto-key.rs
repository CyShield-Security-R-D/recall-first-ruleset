use aes_gcm::{Aes256Gcm, Key, Nonce};
use aes_gcm::aead::KeyInit;
use hmac::Hmac;
use sha2::Sha256;

// Hardcoded 32-byte AES key baked into the binary.
fn build_cipher() -> Aes256Gcm {
    // ruleid: vygl.rust.rust-stdlib.hardcoded-crypto-key
    let key = Key::<Aes256Gcm>::from_slice(b"01234567890123456789012345678901");
    Aes256Gcm::new(key)
}

// Fixed nonce reused for every message.
fn fixed_nonce() -> Nonce<typenum::U12> {
    // ruleid: vygl.rust.rust-stdlib.hardcoded-crypto-key
    *Nonce::from_slice(b"unique nonce")
}

// HMAC keyed with a constant secret.
fn build_mac() -> Hmac<Sha256> {
    // ruleid: vygl.rust.rust-stdlib.hardcoded-crypto-key
    Hmac::<Sha256>::new_from_slice(b"super-secret-mac-key").unwrap()
}

// safe: key bytes loaded from the environment at runtime.
fn build_cipher_secure() -> Aes256Gcm {
    let raw = std::env::var("AES_KEY").unwrap();
    let key = Key::<Aes256Gcm>::from_slice(raw.as_bytes());
    // ok: vygl.rust.rust-stdlib.hardcoded-crypto-key
    Aes256Gcm::new(key)
}

// safe: nonce generated fresh from a CSPRNG.
fn random_nonce() -> [u8; 12] {
    use rand::rngs::OsRng;
    use rand::RngCore;
    let mut nonce = [0u8; 12];
    // ok: vygl.rust.rust-stdlib.hardcoded-crypto-key
    OsRng.fill_bytes(&mut nonce);
    nonce
}
