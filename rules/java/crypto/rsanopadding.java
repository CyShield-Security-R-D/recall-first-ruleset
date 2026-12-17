package vault.wrap;

import java.security.GeneralSecurityException;
import java.util.Properties;

public class KeyWrappingCiphers {

    javax.crypto.Cipher textbookRsa() throws GeneralSecurityException {
        // ruleid: vygl.java.crypto.rsanopadding
        return javax.crypto.Cipher.getInstance("RSA/ECB/NoPadding");
    }

    javax.crypto.Cipher textbookRsaWithProvider() throws GeneralSecurityException {
        // ruleid: vygl.java.crypto.rsanopadding
        javax.crypto.Cipher raw = javax.crypto.Cipher.getInstance("rsa/none/nopadding", "BC");
        return raw;
    }

    javax.crypto.Cipher configuredRsa(Properties settings) throws GeneralSecurityException {
        // ruleid: vygl.java.crypto.rsanopadding
        String transformation = settings.getProperty("wrap.cipher", "RSA/NONE/NoPadding");
        return javax.crypto.Cipher.getInstance(transformation);
    }

    javax.crypto.Cipher oaepRsa() throws GeneralSecurityException {
        // ok: vygl.java.crypto.rsanopadding
        return javax.crypto.Cipher.getInstance("RSA/ECB/OAEPWithSHA-256AndMGF1Padding");
    }

    javax.crypto.Cipher gcmAes() throws GeneralSecurityException {
        // ok: vygl.java.crypto.rsanopadding
        return javax.crypto.Cipher.getInstance("AES/GCM/NoPadding");
    }

    javax.crypto.Cipher configuredOaep(Properties settings) throws GeneralSecurityException {
        // ok: vygl.java.crypto.rsanopadding
        String transformation = settings.getProperty("wrap.cipher", "RSA/ECB/OAEPPadding");
        return javax.crypto.Cipher.getInstance(transformation);
    }
}
