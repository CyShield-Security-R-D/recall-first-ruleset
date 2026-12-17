import java.util.Random;
import java.security.SecureRandom;

public class InsecureRandom {

    public byte[] tokenBytes() {
        // ruleid: vygl.java.java-crypto.insecure-random
        Random rng = new java.util.Random();
        byte[] token = new byte[32];
        rng.nextBytes(token);
        return token;
    }

    public double weakDouble() {
        // ruleid: vygl.java.java-crypto.insecure-random
        return java.lang.Math.random();
    }

    public int weakThreadLocal() {
        // ruleid: vygl.java.java-crypto.insecure-random
        return java.util.concurrent.ThreadLocalRandom.current().nextInt();
    }

    public byte[] secureToken() {
        // ok: vygl.java.java-crypto.insecure-random
        SecureRandom rng = new SecureRandom();
        byte[] token = new byte[32];
        rng.nextBytes(token);
        return token;
    }
}
