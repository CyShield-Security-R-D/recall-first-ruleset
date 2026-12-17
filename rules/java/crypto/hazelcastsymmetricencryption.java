package cluster.bootstrap;

import com.hazelcast.config.Config;
import com.hazelcast.config.NetworkConfig;
import com.hazelcast.config.SSLConfig;
import com.hazelcast.config.SymmetricEncryptionConfig;

public class GridNodeConfigurer {

    Config withSharedSecret(String passphrase) {
        Config node = new Config();
        // ruleid: vygl.java.crypto.hazelcastsymmetricencryption
        SymmetricEncryptionConfig shared = new SymmetricEncryptionConfig();
        shared.setEnabled(true);
        shared.setPassword(passphrase);
        node.getNetworkConfig().setSymmetricEncryptionConfig(shared);
        return node;
    }

    void inlineSharedSecret(NetworkConfig wire) {
        // ruleid: vygl.java.crypto.hazelcastsymmetricencryption
        wire.setSymmetricEncryptionConfig(new com.hazelcast.config.SymmetricEncryptionConfig().setEnabled(true));
    }

    Config withTls(String keystorePath) {
        Config node = new Config();
        // ok: vygl.java.crypto.hazelcastsymmetricencryption
        SSLConfig tls = new SSLConfig();
        tls.setEnabled(true);
        tls.setProperty("keyStore", keystorePath);
        node.getNetworkConfig().setSSLConfig(tls);
        return node;
    }

    boolean usesSharedSecret(NetworkConfig wire) {
        // ok: vygl.java.crypto.hazelcastsymmetricencryption
        SymmetricEncryptionConfig current = wire.getSymmetricEncryptionConfig();
        return current != null && current.isEnabled();
    }
}
