use sha2::{Digest, Sha256};

fn hash_password_md5(password: &str) -> String {
    // ruleid: vygl.rust.web.weak-password-hashing
    let digest = md5::compute(password);
    format!("{:x}", digest)
}

fn hash_password_sha256(password: &[u8]) -> Vec<u8> {
    // ruleid: vygl.rust.web.weak-password-hashing
    Sha256::digest(password).to_vec()
}

fn checksum_file(file_contents: &[u8]) -> Vec<u8> {
    // ok: vygl.rust.web.weak-password-hashing
    Sha256::digest(file_contents).to_vec()
}

fn hash_password_argon2(password: &str) -> String {
    use argon2::{Argon2, PasswordHasher};
    use argon2::password_hash::{SaltString, rand_core::OsRng};
    let salt = SaltString::generate(&mut OsRng);
    // ok: vygl.rust.web.weak-password-hashing
    Argon2::default().hash_password(password.as_bytes(), &salt).unwrap().to_string()
}
