import javax.crypto.spec.SecretKeySpec;
import java.nio.charset.StandardCharsets;

public class HardcodedCryptoKey {

    public SecretKeySpec inlineLiteral() {
        // ruleid: vygl.java.java-crypto.hardcoded-crypto-key
        return new SecretKeySpec("0123456789abcdef".getBytes(StandardCharsets.UTF_8), "AES");
    }

    public SecretKeySpec byteArrayLiteral() {
        // ruleid: vygl.java.java-crypto.hardcoded-crypto-key
        return new SecretKeySpec(new byte[]{1, 2, 3, 4, 5, 6, 7, 8}, "AES");
    }

    public SecretKeySpec localConstant() {
        String key = "hardcodedSecretKey";
        // ruleid: vygl.java.java-crypto.hardcoded-crypto-key
        return new SecretKeySpec(key.getBytes(StandardCharsets.UTF_8), "AES");
    }

    public SecretKeySpec fromEnv() {
        String key = System.getenv("APP_AES_KEY");
        // ok: vygl.java.java-crypto.hardcoded-crypto-key
        return new SecretKeySpec(key.getBytes(StandardCharsets.UTF_8), "AES");
    }
}
