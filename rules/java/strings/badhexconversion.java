package fixtures.checksums;

import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;

public class UploadFingerprint {

    // toHexString drops the leading zero of small bytes, so distinct digests can collide as text.
    public String sha256Loose(String content) throws Exception {
        MessageDigest hasher = MessageDigest.getInstance("SHA-256");
        byte[] raw = hasher.digest(content.getBytes(StandardCharsets.UTF_8));
        StringBuilder text = new StringBuilder();
        // ruleid: vygl.java.strings.badhexconversion
        for (byte piece : raw) {
            text.append(Integer.toHexString(piece));
        }
        return text.toString();
    }

    // Indexed variant with the same flaw.
    public String sha1Loose(byte[] upload) throws Exception {
        MessageDigest hasher = MessageDigest.getInstance("SHA-1");
        byte[] raw = hasher.digest(upload);
        String text = "";
        // ruleid: vygl.java.strings.badhexconversion
        for (int pos = 0; pos < raw.length; pos++) {
            text += Integer.toHexString(raw[pos]);
        }
        return text;
    }

    // Two characters per byte, always.
    public String sha256Padded(String content) throws Exception {
        MessageDigest hasher = MessageDigest.getInstance("SHA-256");
        byte[] raw = hasher.digest(content.getBytes(StandardCharsets.UTF_8));
        StringBuilder text = new StringBuilder(raw.length * 2);
        // ok: vygl.java.strings.badhexconversion
        for (byte piece : raw) {
            text.append(String.format("%02x", piece));
        }
        return text.toString();
    }

    // Hex of an ordinary counter array has nothing to do with a digest.
    public String describeCounters(int[] counters) {
        StringBuilder text = new StringBuilder();
        // ok: vygl.java.strings.badhexconversion
        for (int counter : counters) {
            text.append(Integer.toHexString(counter)).append(' ');
        }
        return text.toString();
    }
}
