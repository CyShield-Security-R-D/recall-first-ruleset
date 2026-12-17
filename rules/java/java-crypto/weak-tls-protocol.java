import javax.net.ssl.SSLContext;

public class WeakTlsProtocol {

    public SSLContext sslv3() throws Exception {
        // ruleid: vygl.java.java-crypto.weak-tls-protocol
        return javax.net.ssl.SSLContext.getInstance("SSLv3");
    }

    public SSLContext tlsv1() throws Exception {
        // ruleid: vygl.java.java-crypto.weak-tls-protocol
        return javax.net.ssl.SSLContext.getInstance("TLSv1");
    }

    public SSLContext genericTls() throws Exception {
        // ruleid: vygl.java.java-crypto.weak-tls-protocol
        return javax.net.ssl.SSLContext.getInstance("TLS");
    }

    public SSLContext tls12() throws Exception {
        // ok: vygl.java.java-crypto.weak-tls-protocol
        return javax.net.ssl.SSLContext.getInstance("TLSv1.2");
    }

    public SSLContext tls13() throws Exception {
        // ok: vygl.java.java-crypto.weak-tls-protocol
        return javax.net.ssl.SSLContext.getInstance("TLSv1.3");
    }
}
