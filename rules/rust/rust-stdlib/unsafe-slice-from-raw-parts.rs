use std::env;

// Attacker-controlled length parsed from a CLI argument drives an unsafe slice.
fn read_with_user_len(buf: *const u8) {
    let len: usize = env::args().nth(1).unwrap().parse().unwrap();
    unsafe {
        // ruleid: vygl.rust.rust-stdlib.unsafe-slice-from-raw-parts
        let s = std::slice::from_raw_parts(buf, len);
        println!("{}", s.len());
    }
}

// Length comes off the wire (length-prefixed frame) without validation.
fn read_frame(ptr: *const u8, header: [u8; 4]) {
    let len = u32::from_be_bytes(header) as usize;
    unsafe {
        // ruleid: vygl.rust.rust-stdlib.unsafe-slice-from-raw-parts
        let frame = slice::from_raw_parts(ptr, len);
        let _ = frame;
    }
}

// Env-controlled capacity reinterpreted as a Vec over a raw allocation.
fn rebuild_vec(ptr: *mut u32, cap_str: String) {
    let cap: usize = cap_str.parse().unwrap();
    unsafe {
        // ruleid: vygl.rust.rust-stdlib.unsafe-slice-from-raw-parts
        let v = Vec::from_raw_parts(ptr, cap, cap);
        let _ = v;
    }
}

// safe: length is a compile-time constant matching the real allocation.
fn read_fixed(buf: *const u8) {
    const LEN: usize = 16;
    unsafe {
        // ok: vygl.rust.rust-stdlib.unsafe-slice-from-raw-parts
        let s = std::slice::from_raw_parts(buf, LEN);
        let _ = s;
    }
}
