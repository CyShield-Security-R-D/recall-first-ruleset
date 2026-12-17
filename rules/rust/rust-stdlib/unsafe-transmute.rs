use std::mem;

// Transmuting raw bytes into a reference: UB if alignment/validity is wrong.
fn bytes_to_ref(bytes: &[u8; 8]) -> &u64 {
    unsafe {
        // ruleid: vygl.rust.rust-stdlib.unsafe-transmute
        mem::transmute(bytes)
    }
}

// Transmute used to forge a function pointer from an integer.
fn int_to_fn(addr: usize) -> fn() {
    unsafe {
        // ruleid: vygl.rust.rust-stdlib.unsafe-transmute
        std::mem::transmute(addr)
    }
}

// transmute_copy to reinterpret a struct as bytes.
fn copy_bits<T>(value: &T) -> [u8; 16] {
    unsafe {
        // ruleid: vygl.rust.rust-stdlib.unsafe-transmute
        mem::transmute_copy(value)
    }
}

// safe: integer reinterpretation via the documented bit-cast helper.
fn float_bits(f: f32) -> u32 {
    // ok: vygl.rust.rust-stdlib.unsafe-transmute
    f.to_bits()
}

// safe: widening conversion via a checked/explicit cast.
fn widen(x: u8) -> u32 {
    // ok: vygl.rust.rust-stdlib.unsafe-transmute
    x as u32
}
