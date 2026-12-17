import javax.crypto.Cipher;

public class WeakCipherAlgorithm {

    public Cipher legacyDes() throws Exception {
        // ruleid: vygl.java.java-crypto.weak-cipher-algorithm
        return javax.crypto.Cipher.getInstance("DES/CBC/PKCS5Padding");
    }

    public Cipher tripleDes() throws Exception {
        // ruleid: vygl.java.java-crypto.weak-cipher-algorithm
        return javax.crypto.Cipher.getInstance("DESede/ECB/NoPadding");
    }

    public Cipher streamRc4() throws Exception {
        // ruleid: vygl.java.java-crypto.weak-cipher-algorithm
        return javax.crypto.Cipher.getInstance("RC4");
    }

    public Cipher legacyBlowfish() throws Exception {
        // ruleid: vygl.java.java-crypto.weak-cipher-algorithm
        return javax.crypto.Cipher.getInstance("Blowfish/CBC/PKCS5Padding");
    }

    public Cipher modern() throws Exception {
        // ok: vygl.java.java-crypto.weak-cipher-algorithm
        return javax.crypto.Cipher.getInstance("AES/GCM/NoPadding");
    }
}
