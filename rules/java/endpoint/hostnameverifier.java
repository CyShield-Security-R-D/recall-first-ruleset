package mailrelay.tls;

import javax.net.ssl.*;

class AcceptEveryHost implements HostnameVerifier {
    // ruleid: vygl.java.endpoint.hostnameverifier
    public boolean verify(String peerHost, SSLSession tlsSession) {
        return true;
    }
}

class LoggingAcceptEveryHost implements HostnameVerifier {
    // ruleid: vygl.java.endpoint.hostnameverifier
    public boolean verify(String peerHost, SSLSession tlsSession) {
        System.out.println("relay peer: " + peerHost);
        return true;
    }
}

class DelegatingHostCheck implements HostnameVerifier {
    private final HostnameVerifier builtin = HttpsURLConnection.getDefaultHostnameVerifier();

    // ok: vygl.java.endpoint.hostnameverifier
    public boolean verify(String peerHost, SSLSession tlsSession) {
        return builtin.verify(peerHost, tlsSession);
    }
}

class PinnedRelayHostCheck implements HostnameVerifier {
    // ok: vygl.java.endpoint.hostnameverifier
    public boolean verify(String peerHost, SSLSession tlsSession) {
        boolean matches = "smtp-out.example.net".equalsIgnoreCase(peerHost);
        return matches;
    }
}

class RelayHealthProbe {
    // ok: vygl.java.endpoint.hostnameverifier
    public boolean verify(String peerHost) {
        return true;
    }
}
