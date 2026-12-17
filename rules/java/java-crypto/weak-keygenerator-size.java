import javax.crypto.KeyGenerator;
import javax.crypto.SecretKey;

public class WeakKeygeneratorSize {

    public SecretKey weakAes() throws Exception {
        KeyGenerator keyGen = KeyGenerator.getInstance("AES");
        // ruleid: vygl.java.java-crypto.weak-keygenerator-size
        keyGen.init(64);
        return keyGen.generateKey();
    }

    public SecretKey strongAes() throws Exception {
        KeyGenerator keyGen = KeyGenerator.getInstance("AES");
        // ok: vygl.java.java-crypto.weak-keygenerator-size
        keyGen.init(256);
        return keyGen.generateKey();
    }
}
