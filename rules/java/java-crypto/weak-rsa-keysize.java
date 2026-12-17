import java.security.KeyPairGenerator;
import java.security.KeyPair;

public class WeakRsaKeysize {

    public KeyPair weakRsa() throws Exception {
        KeyPairGenerator kpg = KeyPairGenerator.getInstance("RSA");
        // ruleid: vygl.java.java-crypto.weak-rsa-keysize
        kpg.initialize(1024);
        return kpg.generateKeyPair();
    }

    public KeyPair strongRsa() throws Exception {
        KeyPairGenerator kpg = KeyPairGenerator.getInstance("RSA");
        // ok: vygl.java.java-crypto.weak-rsa-keysize
        kpg.initialize(4096);
        return kpg.generateKeyPair();
    }
}
