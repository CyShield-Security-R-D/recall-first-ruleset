use std::env;

// Address parsed from a CLI argument, cast to a pointer and read.
fn peek() -> u8 {
    let addr: usize = env::args().nth(1).unwrap().parse().unwrap();
    unsafe {
        // ruleid: vygl.rust.rust-stdlib.unsafe-int-to-pointer-deref
        *(addr as *const u8)
    }
}

// Attacker-controlled address written through a raw mut pointer.
fn poke(value: u32) {
    let addr: usize = std::env::var("TARGET_ADDR").unwrap().parse().unwrap();
    unsafe {
        // ruleid: vygl.rust.rust-stdlib.unsafe-int-to-pointer-deref
        (addr as *mut u32).write(value);
    }
}

// Address decoded from a network frame, then read via ptr::read.
fn read_frame_addr(header: [u8; 8]) -> u64 {
    let addr = u64::from_be_bytes(header) as usize;
    unsafe {
        // ruleid: vygl.rust.rust-stdlib.unsafe-int-to-pointer-deref
        std::ptr::read(addr as *const u64)
    }
}

// safe: dereference a pointer obtained from a real, owned reference.
fn deref_owned(value: &u32) -> u32 {
    let ptr: *const u32 = value;
    unsafe {
        // ok: vygl.rust.rust-stdlib.unsafe-int-to-pointer-deref
        *ptr
    }
}
