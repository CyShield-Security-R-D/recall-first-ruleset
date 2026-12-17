import javax.crypto.Cipher;

public class RsaNoOaepPadding {

    public Cipher rsaNoPad() throws Exception {
        // ruleid: vygl.java.java-crypto.rsa-no-oaep-padding
        return javax.crypto.Cipher.getInstance("RSA/ECB/NoPadding");
    }

    public Cipher rsaPkcs1() throws Exception {
        // ruleid: vygl.java.java-crypto.rsa-no-oaep-padding
        return javax.crypto.Cipher.getInstance("RSA/ECB/PKCS1Padding");
    }

    public Cipher rsaOaep() throws Exception {
        // ok: vygl.java.java-crypto.rsa-no-oaep-padding
        return javax.crypto.Cipher.getInstance("RSA/ECB/OAEPWithSHA-256AndMGF1Padding");
    }
}
