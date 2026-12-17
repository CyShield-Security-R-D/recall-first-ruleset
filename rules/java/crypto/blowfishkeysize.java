package archive.keys;

import java.security.GeneralSecurityException;
import javax.crypto.SecretKey;

public class BackupKeyProvider {

    SecretKey shortArchiveKey() throws GeneralSecurityException {
        javax.crypto.KeyGenerator maker = javax.crypto.KeyGenerator.getInstance("Blowfish");
        // ruleid: vygl.java.crypto.blowfishkeysize
        maker.init(64);
        return maker.generateKey();
    }

    SecretKey providerArchiveKey() throws GeneralSecurityException {
        javax.crypto.KeyGenerator maker = javax.crypto.KeyGenerator.getInstance("Blowfish", "SunJCE");
        // ruleid: vygl.java.crypto.blowfishkeysize
        maker.init(112);
        return maker.generateKey();
    }

    SecretKey longArchiveKey() throws GeneralSecurityException {
        javax.crypto.KeyGenerator maker = javax.crypto.KeyGenerator.getInstance("Blowfish");
        // ok: vygl.java.crypto.blowfishkeysize
        maker.init(256);
        return maker.generateKey();
    }

    SecretKey boundaryArchiveKey() throws GeneralSecurityException {
        javax.crypto.KeyGenerator maker = javax.crypto.KeyGenerator.getInstance("Blowfish");
        // ok: vygl.java.crypto.blowfishkeysize
        maker.init(128);
        return maker.generateKey();
    }

    SecretKey macKey() throws GeneralSecurityException {
        javax.crypto.KeyGenerator maker = javax.crypto.KeyGenerator.getInstance("HmacSHA256");
        // ok: vygl.java.crypto.blowfishkeysize
        maker.init(96);
        return maker.generateKey();
    }
}
