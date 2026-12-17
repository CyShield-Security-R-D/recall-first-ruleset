import java.security.MessageDigest;

public class WeakMessageDigest {

    public MessageDigest md5() throws Exception {
        // ruleid: vygl.java.java-crypto.weak-message-digest
        return java.security.MessageDigest.getInstance("MD5");
    }

    public MessageDigest sha1() throws Exception {
        // ruleid: vygl.java.java-crypto.weak-message-digest
        return java.security.MessageDigest.getInstance("SHA-1");
    }

    public MessageDigest sha1Alias() throws Exception {
        // ruleid: vygl.java.java-crypto.weak-message-digest
        return java.security.MessageDigest.getInstance("SHA");
    }

    public MessageDigest sha256() throws Exception {
        // ok: vygl.java.java-crypto.weak-message-digest
        return java.security.MessageDigest.getInstance("SHA-256");
    }
}
