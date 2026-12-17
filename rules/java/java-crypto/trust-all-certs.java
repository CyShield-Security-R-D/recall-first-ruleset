import javax.net.ssl.X509TrustManager;
import java.security.cert.X509Certificate;
import java.security.cert.CertificateException;

public class TrustAllCerts {

    public X509TrustManager insecure() {
        return new X509TrustManager() {
            // ruleid: vygl.java.java-crypto.trust-all-certs
            public void checkServerTrusted(X509Certificate[] chain, String authType) { }

            // ruleid: vygl.java.java-crypto.trust-all-certs
            public void checkClientTrusted(X509Certificate[] chain, String authType) { }

            public X509Certificate[] getAcceptedIssuers() {
                return new X509Certificate[0];
            }
        };
    }

    public X509TrustManager validating(final java.security.cert.PKIXParameters params) {
        return new X509TrustManager() {
            // ok: vygl.java.java-crypto.trust-all-certs
            public void checkServerTrusted(X509Certificate[] chain, String authType)
                    throws CertificateException {
                if (chain == null || chain.length == 0) {
                    throw new CertificateException("empty chain");
                }
                chain[0].checkValidity();
            }

            public void checkClientTrusted(X509Certificate[] chain, String authType)
                    throws CertificateException {
                if (chain == null || chain.length == 0) {
                    throw new CertificateException("empty chain");
                }
            }

            public X509Certificate[] getAcceptedIssuers() {
                return new X509Certificate[0];
            }
        };
    }
}
