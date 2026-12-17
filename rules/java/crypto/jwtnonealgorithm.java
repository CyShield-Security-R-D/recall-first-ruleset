package kiosk.auth;

import com.auth0.jwt.*;
import com.auth0.jwt.algorithms.*;
import java.security.interfaces.*;

public class KioskSessionTokens {

    String anonymousPass(String kioskId) {
        // ruleid: vygl.java.crypto.jwtnonealgorithm
        return JWT.create().withClaim("kiosk", kioskId).sign(Algorithm.none());
    }

    String debugPass(String kioskId) {
        // ruleid: vygl.java.crypto.jwtnonealgorithm
        Algorithm unsigned = com.auth0.jwt.algorithms.Algorithm.none();
        return JWT.create().withIssuer("kiosk-debug").withSubject(kioskId).sign(unsigned);
    }

    String operatorPass(String kioskId, byte[] sharedKey) {
        // ok: vygl.java.crypto.jwtnonealgorithm
        return JWT.create().withClaim("kiosk", kioskId).sign(Algorithm.HMAC256(sharedKey));
    }

    String servicePass(String kioskId, RSAPublicKey pub, RSAPrivateKey priv) {
        // ok: vygl.java.crypto.jwtnonealgorithm
        Algorithm rsa = Algorithm.RSA256(pub, priv);
        return JWT.create().withSubject(kioskId).sign(rsa);
    }

    boolean isUnsigned(String headerAlg) {
        // ok: vygl.java.crypto.jwtnonealgorithm
        return "none".equalsIgnoreCase(headerAlg);
    }
}
