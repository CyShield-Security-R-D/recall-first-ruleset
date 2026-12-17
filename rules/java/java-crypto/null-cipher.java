import javax.crypto.Cipher;
import javax.crypto.NullCipher;

public class NullCipherUse {

    public Cipher noOp() {
        // ruleid: vygl.java.java-crypto.null-cipher
        return new NullCipher();
    }

    public Cipher real() throws Exception {
        // ok: vygl.java.java-crypto.null-cipher
        return Cipher.getInstance("AES/GCM/NoPadding");
    }
}
