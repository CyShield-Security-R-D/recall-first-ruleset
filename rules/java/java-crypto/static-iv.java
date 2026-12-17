import javax.crypto.spec.IvParameterSpec;
import java.security.SecureRandom;
import java.nio.charset.StandardCharsets;

public class StaticIv {

    public IvParameterSpec zeroIv() {
        // ruleid: vygl.java.java-crypto.static-iv
        return new IvParameterSpec(new byte[]{0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0});
    }

    public IvParameterSpec literalIv() {
        // ruleid: vygl.java.java-crypto.static-iv
        return new IvParameterSpec("1234567890123456".getBytes(StandardCharsets.UTF_8));
    }

    public IvParameterSpec randomIv() {
        byte[] iv = new byte[16];
        new SecureRandom().nextBytes(iv);
        // ok: vygl.java.java-crypto.static-iv
        return new IvParameterSpec(iv);
    }
}

class StaticIvLocalBinding {
    void bad() throws Exception {
        byte[] initializationVector = {0x00, 0x00, 0x00, 0x00};
        // ruleid: vygl.java.java-crypto.static-iv
        javax.crypto.spec.IvParameterSpec spec = new javax.crypto.spec.IvParameterSpec(initializationVector);
    }

    void good(byte[] random) throws Exception {
        // ok: vygl.java.java-crypto.static-iv
        javax.crypto.spec.IvParameterSpec spec = new javax.crypto.spec.IvParameterSpec(random);
    }
}
