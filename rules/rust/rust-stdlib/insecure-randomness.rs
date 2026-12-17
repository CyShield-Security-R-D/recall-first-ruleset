use rand::Rng;
use rand::rngs::SmallRng;
use rand::SeedableRng;

// Non-CSPRNG generating a session token.
fn generate_session_token() -> u64 {
    // ruleid: vygl.rust.rust-stdlib.insecure-randomness
    rand::thread_rng().gen::<u64>()
}

// SmallRng seeding a reset secret.
fn make_reset_secret() -> SmallRng {
    // ruleid: vygl.rust.rust-stdlib.insecure-randomness
    SmallRng::seed_from_u64(42)
}

// rand::random used for an API key value.
fn new_api_key() -> [u8; 16] {
    // ruleid: vygl.rust.rust-stdlib.insecure-randomness
    rand::random::<[u8; 16]>()
}

// safe: non-security use of thread_rng (picking a UI color), name not sensitive.
fn pick_color() -> u8 {
    // ok: vygl.rust.rust-stdlib.insecure-randomness
    rand::thread_rng().gen_range(0..8)
}

// safe: token generated from a CSPRNG.
fn generate_token_secure() -> [u8; 32] {
    use rand::rngs::OsRng;
    let mut buf = [0u8; 32];
    // ok: vygl.rust.rust-stdlib.insecure-randomness
    OsRng.fill_bytes(&mut buf);
    buf
}
