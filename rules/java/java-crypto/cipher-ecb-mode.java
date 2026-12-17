import javax.crypto.Cipher;

public class CipherEcbMode {

    public Cipher aesEcb() throws Exception {
        // ruleid: vygl.java.java-crypto.cipher-ecb-mode
        return javax.crypto.Cipher.getInstance("AES/ECB/PKCS5Padding");
    }

    public Cipher aesEcbNoPad() throws Exception {
        // ruleid: vygl.java.java-crypto.cipher-ecb-mode
        return javax.crypto.Cipher.getInstance("AES/ECB/NoPadding");
    }

    public Cipher aesCbc() throws Exception {
        // ok: vygl.java.java-crypto.cipher-ecb-mode
        return javax.crypto.Cipher.getInstance("AES/CBC/PKCS5Padding");
    }

    public Cipher aesGcm() throws Exception {
        // ok: vygl.java.java-crypto.cipher-ecb-mode
        return javax.crypto.Cipher.getInstance("AES/GCM/NoPadding");
    }
}
