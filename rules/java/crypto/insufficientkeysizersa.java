package licensing.keys;

import java.math.BigInteger;
import java.security.*;
import java.security.spec.RSAKeyGenParameterSpec;

public class LicenseSigningKeys {

    KeyPair legacyRsa() throws GeneralSecurityException {
        KeyPairGenerator factory = KeyPairGenerator.getInstance("RSA");
        // ruleid: vygl.java.crypto.insufficientkeysizersa
        factory.initialize(1024);
        return factory.generateKeyPair();
    }

    KeyPair legacyDsa(SecureRandom entropy) throws GeneralSecurityException {
        KeyPairGenerator factory = KeyPairGenerator.getInstance("DSA", "SUN");
        // ruleid: vygl.java.crypto.insufficientkeysizersa
        factory.initialize(512, entropy);
        return factory.generateKeyPair();
    }

    KeyPair legacySpec() throws GeneralSecurityException {
        KeyPairGenerator factory = KeyPairGenerator.getInstance("RSA");
        // ruleid: vygl.java.crypto.insufficientkeysizersa
        factory.initialize(new RSAKeyGenParameterSpec(1536, BigInteger.valueOf(65537)));
        return factory.generateKeyPair();
    }

    KeyPair currentRsa() throws GeneralSecurityException {
        KeyPairGenerator factory = KeyPairGenerator.getInstance("RSA");
        // ok: vygl.java.crypto.insufficientkeysizersa
        factory.initialize(3072);
        return factory.generateKeyPair();
    }

    KeyPair currentSpec() throws GeneralSecurityException {
        KeyPairGenerator factory = KeyPairGenerator.getInstance("RSA");
        // ok: vygl.java.crypto.insufficientkeysizersa
        factory.initialize(new RSAKeyGenParameterSpec(4096, RSAKeyGenParameterSpec.F4));
        return factory.generateKeyPair();
    }

    KeyPair curveKey() throws GeneralSecurityException {
        KeyPairGenerator factory = KeyPairGenerator.getInstance("EC");
        // ok: vygl.java.crypto.insufficientkeysizersa
        factory.initialize(384);
        return factory.generateKeyPair();
    }
}
