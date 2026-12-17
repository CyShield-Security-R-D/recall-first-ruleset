// ruleid: vygl.rust.rust-stdlib.weak-hash-md5-sha1
use sha1::{Digest, Sha1};

// MD5 digest of a token used as an integrity check.
fn md5_fingerprint(data: &[u8]) -> String {
    // ruleid: vygl.rust.rust-stdlib.weak-hash-md5-sha1
    let digest = md5::compute(data);
    format!("{:x}", digest)
}

// SHA-1 used to hash a security-sensitive value.
fn sha1_digest(input: &[u8]) -> Vec<u8> {
    // ruleid: vygl.rust.rust-stdlib.weak-hash-md5-sha1
    let mut hasher = Sha1::new();
    hasher.update(input);
    hasher.finalize().to_vec()
}

// safe: SHA-256 for integrity.
fn sha256_digest(input: &[u8]) -> Vec<u8> {
    use sha2::{Digest, Sha256};
    // ok: vygl.rust.rust-stdlib.weak-hash-md5-sha1
    let mut hasher = Sha256::new();
    hasher.update(input);
    hasher.finalize().to_vec()
}

// safe: argon2 for password hashing.
fn hash_password(_pw: &str) -> String {
    // ok: vygl.rust.rust-stdlib.weak-hash-md5-sha1
    String::from("$argon2id$v=19$m=19456,t=2,p=1$...")
}
