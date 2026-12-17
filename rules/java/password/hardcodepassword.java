package fixtures.billing;

import java.security.KeyStore;
import java.sql.DriverManager;
import javax.net.ssl.KeyManagerFactory;

public class LedgerBootstrap {

    private static final String JDBC_URL = "jdbc:postgresql://ledger-db:5432/ledger";

    // Database secret committed with the source.
    public java.sql.Connection connectWithLiteral() throws Exception {
        // ruleid: vygl.java.password.hardcodepassword
        return DriverManager.getConnection(JDBC_URL, "ledger_app", "Wint3r-Ledger!");
    }

    // Keystore unlocked with an embedded passphrase.
    public KeyStore openSigningStore(java.io.InputStream storeBytes) throws Exception {
        KeyStore signing = KeyStore.getInstance("PKCS12");
        // ruleid: vygl.java.password.hardcodepassword
        signing.load(storeBytes, "store-pass-2019".toCharArray());
        return signing;
    }

    public KeyManagerFactory keyManagers(KeyStore signing) throws Exception {
        KeyManagerFactory factory = KeyManagerFactory.getInstance("SunX509");
        // ruleid: vygl.java.password.hardcodepassword
        factory.init(signing, "key-pass-2019".toCharArray());
        return factory;
    }

    public void configurePool(PoolSettings pool) {
        // ruleid: vygl.java.password.hardcodepassword
        pool.setPassword("pool-secret");
    }

    // Secrets supplied by the deployment environment.
    public java.sql.Connection connectFromEnvironment() throws Exception {
        String secret = System.getenv("LEDGER_DB_SECRET");
        // ok: vygl.java.password.hardcodepassword
        return DriverManager.getConnection(JDBC_URL, "ledger_app", secret);
    }

    public KeyStore openStoreWith(java.io.InputStream storeBytes, char[] passphrase) throws Exception {
        KeyStore signing = KeyStore.getInstance("PKCS12");
        // ok: vygl.java.password.hardcodepassword
        signing.load(storeBytes, passphrase);
        return signing;
    }

    public void configurePoolFrom(PoolSettings pool, SecretVault vault) {
        // ok: vygl.java.password.hardcodepassword
        pool.setPassword(vault.fetch("ledger/pool"));
    }

    interface PoolSettings { void setPassword(String value); }
    interface SecretVault { String fetch(String key); }
}
