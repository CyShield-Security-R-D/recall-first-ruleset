package media.dedupe;

import org.apache.commons.codec.digest.DigestUtils;

public class UploadChecksumService {

    String thumbnailKey(byte[] pixels) {
        // ruleid: vygl.java.crypto.md5digestutils
        return DigestUtils.md5Hex(pixels);
    }

    byte[] rawChecksum(java.io.InputStream upload) throws java.io.IOException {
        // ruleid: vygl.java.crypto.md5digestutils
        byte[] sum = org.apache.commons.codec.digest.DigestUtils.md5(upload);
        return sum;
    }

    java.security.MessageDigest streamingChecksum() {
        // ruleid: vygl.java.crypto.md5digestutils
        return DigestUtils.getMd5Digest();
    }

    String contentAddress(byte[] pixels) {
        // ok: vygl.java.crypto.md5digestutils
        return DigestUtils.sha256Hex(pixels);
    }

    byte[] strongChecksum(String caption) {
        // ok: vygl.java.crypto.md5digestutils
        return DigestUtils.sha3_512(caption);
    }

    java.security.MessageDigest strongStreaming() {
        // ok: vygl.java.crypto.md5digestutils
        return DigestUtils.getSha512Digest();
    }
}
