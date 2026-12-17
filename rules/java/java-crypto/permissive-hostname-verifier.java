import javax.net.ssl.HostnameVerifier;
import javax.net.ssl.SSLSession;

public class PermissiveHostnameVerifier {

    public HostnameVerifier insecure() {
        return new HostnameVerifier() {
            // ruleid: vygl.java.java-crypto.permissive-hostname-verifier
            public boolean verify(String hostname, SSLSession session) {
                return true;
            }
        };
    }

    public HostnameVerifier checking(final String expected) {
        return new HostnameVerifier() {
            // ok: vygl.java.java-crypto.permissive-hostname-verifier
            public boolean verify(String hostname, SSLSession session) {
                if (hostname == null) {
                    return false;
                }
                return hostname.equals(expected);
            }
        };
    }
}
