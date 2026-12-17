import javax.crypto.spec.PBEKeySpec;

public class WeakPbeIterations {

    public PBEKeySpec weak(char[] password, byte[] salt) {
        // ruleid: vygl.java.java-crypto.weak-pbe-iterations
        return new PBEKeySpec(password, salt, 1000, 256);
    }

    public PBEKeySpec strong(char[] password, byte[] salt) {
        // ok: vygl.java.java-crypto.weak-pbe-iterations
        return new PBEKeySpec(password, salt, 600000, 256);
    }
}
