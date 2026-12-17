package firmware.verify;

import java.security.GeneralSecurityException;

public class ImageIntegrityChecker {

    byte[] legacyChecksum(byte[] image) throws GeneralSecurityException {
        // ruleid: vygl.java.crypto.weakmessagedigest
        java.security.MessageDigest hasher = java.security.MessageDigest.getInstance("MD5");
        return hasher.digest(image);
    }

    byte[] legacyChecksumWithProvider(byte[] image) throws GeneralSecurityException {
        // ruleid: vygl.java.crypto.weakmessagedigest
        return java.security.MessageDigest.getInstance("SHA-1", "SUN").digest(image);
    }

    java.security.Signature legacyVerifier() throws GeneralSecurityException {
        // ruleid: vygl.java.crypto.weakmessagedigest
        return java.security.Signature.getInstance("SHA1withRSA");
    }

    byte[] currentChecksum(byte[] image) throws GeneralSecurityException {
        // ok: vygl.java.crypto.weakmessagedigest
        java.security.MessageDigest hasher = java.security.MessageDigest.getInstance("SHA-256");
        return hasher.digest(image);
    }

    java.security.Signature currentVerifier() throws GeneralSecurityException {
        // ok: vygl.java.crypto.weakmessagedigest
        return java.security.Signature.getInstance("SHA384withECDSA");
    }

    byte[] configuredChecksum(String algorithmName, byte[] image) throws GeneralSecurityException {
        // ok: vygl.java.crypto.weakmessagedigest
        return java.security.MessageDigest.getInstance(algorithmName).digest(image);
    }
}
