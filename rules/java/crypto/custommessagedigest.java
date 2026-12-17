package ledger.hashing;

import java.security.*;

// ruleid: vygl.java.crypto.custommessagedigest
class RollingXorDigest extends MessageDigest {

    private int state = 0x5f;

    RollingXorDigest() {
        super("ROLLING-XOR");
    }

    @Override
    protected void engineUpdate(byte piece) {
        state = (state << 1) ^ piece;
    }

    @Override
    protected void engineUpdate(byte[] chunk, int from, int count) {
        for (int i = from; i < from + count; i++) {
            engineUpdate(chunk[i]);
        }
    }

    @Override
    protected byte[] engineDigest() {
        return new byte[] {(byte) state, (byte) (state >> 8)};
    }

    @Override
    protected void engineReset() {
        state = 0x5f;
    }
}

// ruleid: vygl.java.crypto.custommessagedigest
class NoopDigest extends java.security.MessageDigest {
    NoopDigest() { super("NOOP"); }
    protected void engineUpdate(byte piece) { }
    protected void engineUpdate(byte[] chunk, int from, int count) { }
    protected byte[] engineDigest() { return new byte[0]; }
    protected void engineReset() { }
}

// ok: vygl.java.crypto.custommessagedigest
class EntryFingerprinter {
    byte[] fingerprint(byte[] entry) throws NoSuchAlgorithmException {
        MessageDigest strong = MessageDigest.getInstance("SHA-512");
        return strong.digest(entry);
    }
}

// ok: vygl.java.crypto.custommessagedigest
class AuditOutputStream extends java.io.FilterOutputStream {
    AuditOutputStream(java.io.OutputStream target) { super(target); }
}
