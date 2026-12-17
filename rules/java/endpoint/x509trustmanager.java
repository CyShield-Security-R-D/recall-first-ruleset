package mailrelay.tls;

import java.security.cert.*;
import javax.net.ssl.*;

class BlindTrust implements X509TrustManager {
    // ruleid: vygl.java.endpoint.x509trustmanager
    public void checkClientTrusted(X509Certificate[] presented, String keyExchange) {}

    // ruleid: vygl.java.endpoint.x509trustmanager
    public void checkServerTrusted(X509Certificate[] presented, String keyExchange) {}

    // ruleid: vygl.java.endpoint.x509trustmanager
    public X509Certificate[] getAcceptedIssuers() { return null; }
}

class DelegatingTrust implements X509TrustManager {
    private final X509TrustManager platform;
    private final X509Certificate[] roots;

    DelegatingTrust(X509TrustManager platform, X509Certificate[] roots) {
        this.platform = platform;
        this.roots = roots;
    }

    // ok: vygl.java.endpoint.x509trustmanager
    public void checkClientTrusted(X509Certificate[] presented, String keyExchange) throws CertificateException {
        platform.checkClientTrusted(presented, keyExchange);
    }

    // ok: vygl.java.endpoint.x509trustmanager
    public void checkServerTrusted(X509Certificate[] presented, String keyExchange) throws CertificateException {
        if (presented == null || presented.length == 0) {
            throw new CertificateException("relay presented no certificate chain");
        }
        platform.checkServerTrusted(presented, keyExchange);
    }

    // ok: vygl.java.endpoint.x509trustmanager
    public X509Certificate[] getAcceptedIssuers() { return roots; }
}
