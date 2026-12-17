package gateway.tls;

import java.security.GeneralSecurityException;
import java.util.Properties;

public class UpstreamContextFactory {

    javax.net.ssl.SSLContext ancientContext() throws GeneralSecurityException {
        // ruleid: vygl.java.crypto.weaktlsprotocolsslcontext
        return javax.net.ssl.SSLContext.getInstance("SSLv3");
    }

    javax.net.ssl.SSLContext outdatedContext() throws GeneralSecurityException {
        // ruleid: vygl.java.crypto.weaktlsprotocolsslcontext
        javax.net.ssl.SSLContext outdated = javax.net.ssl.SSLContext.getInstance("TLSv1.1", "SunJSSE");
        return outdated;
    }

    javax.net.ssl.SSLContext configuredContext(Properties gatewayProps) throws GeneralSecurityException {
        // ruleid: vygl.java.crypto.weaktlsprotocolsslcontext
        String version = gatewayProps.getProperty("upstream.tls.version", "SSLv3");
        return javax.net.ssl.SSLContext.getInstance(version);
    }

    javax.net.ssl.SSLContext modernContext() throws GeneralSecurityException {
        // ok: vygl.java.crypto.weaktlsprotocolsslcontext
        return javax.net.ssl.SSLContext.getInstance("TLSv1.3");
    }

    javax.net.ssl.SSLContext negotiatedContext() throws GeneralSecurityException {
        // ok: vygl.java.crypto.weaktlsprotocolsslcontext
        return javax.net.ssl.SSLContext.getInstance("TLS", "SunJSSE");
    }

    javax.net.ssl.SSLContext configuredModern(Properties gatewayProps) throws GeneralSecurityException {
        // ok: vygl.java.crypto.weaktlsprotocolsslcontext
        String version = gatewayProps.getProperty("upstream.tls.version", "TLSv1.2");
        return javax.net.ssl.SSLContext.getInstance(version);
    }
}
