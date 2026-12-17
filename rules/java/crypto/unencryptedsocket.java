package telemetry.net;

import java.io.IOException;
import java.net.*;
import javax.net.ssl.*;

public class MeterLink {

    Socket dialCollector(String collectorHost) throws IOException {
        // ruleid: vygl.java.crypto.unencryptedsocket
        Socket link = new Socket(collectorHost, 5140);
        link.setSoTimeout(3000);
        return link;
    }

    java.net.Socket dialUnconnected() {
        // ruleid: vygl.java.crypto.unencryptedsocket
        return new java.net.Socket();
    }

    ServerSocket openListener(int port) throws IOException {
        // ruleid: vygl.java.crypto.unencryptedsocket
        return new ServerSocket(port, 16);
    }

    java.net.ServerSocket openLoopback() throws IOException {
        // ruleid: vygl.java.crypto.unencryptedsocket
        return new java.net.ServerSocket(0, 1, InetAddress.getLoopbackAddress());
    }

    Socket dialCollectorTls(String collectorHost) throws IOException {
        // ok: vygl.java.crypto.unencryptedsocket
        return SSLSocketFactory.getDefault().createSocket(collectorHost, 6514);
    }

    ServerSocket openTlsListener(int port) throws IOException {
        // ok: vygl.java.crypto.unencryptedsocket
        return SSLServerSocketFactory.getDefault().createServerSocket(port);
    }

    InetSocketAddress collectorAddress(String collectorHost) {
        // ok: vygl.java.crypto.unencryptedsocket
        return new InetSocketAddress(collectorHost, 6514);
    }
}
