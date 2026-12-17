package payroll.security;

import com.auth0.jwt.JWT;
import com.auth0.jwt.algorithms.Algorithm;

public class PayslipTokenSigner {

    private static final String EMBEDDED_KEY = "p4yr0ll-signing-material";
    private final String vaultKey;

    PayslipTokenSigner(String vaultKey) {
        this.vaultKey = vaultKey;
    }

    String signInline(String employee) {
        // ruleid: vygl.java.crypto.jwthardcodedsecret
        Algorithm mac = Algorithm.HMAC256("correct-horse-battery");
        return JWT.create().withSubject(employee).sign(mac);
    }

    String signWithField(String employee) {
        // ruleid: vygl.java.crypto.jwthardcodedsecret
        return JWT.create().withSubject(employee).sign(Algorithm.HMAC512(EMBEDDED_KEY));
    }

    String signWithLocal(String employee) {
        String fallback = "dev-only-fallback";
        // ruleid: vygl.java.crypto.jwthardcodedsecret
        Algorithm mac = Algorithm.HMAC384(fallback);
        return JWT.create().withSubject(employee).sign(mac);
    }

    String signWithVault(String employee) {
        // ok: vygl.java.crypto.jwthardcodedsecret
        Algorithm mac = Algorithm.HMAC256(vaultKey);
        return JWT.create().withSubject(employee).sign(mac);
    }

    String signWithEnvironment(String employee) {
        String fromEnv = System.getenv("PAYSLIP_JWT_KEY");
        // ok: vygl.java.crypto.jwthardcodedsecret
        return JWT.create().withSubject(employee).sign(Algorithm.HMAC384(fromEnv));
    }
}
