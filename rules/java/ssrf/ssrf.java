package fixtures.previews;

import java.io.InputStream;
import java.net.InetSocketAddress;
import java.net.Socket;
import java.net.URI;
import java.net.URL;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import javax.imageio.ImageIO;

public class LinkPreviewFetcher {

    private final HttpClient http = HttpClient.newHttpClient();

    // Whatever address the user pasted is fetched from inside the network.
    public InputStream fetchPage(String pastedLink) throws Exception {
        // ruleid: vygl.java.ssrf.ssrf
        return new URL(pastedLink).openStream();
    }

    public int probeStatus(String pastedLink) throws Exception {
        // ruleid: vygl.java.ssrf.ssrf
        return ((java.net.HttpURLConnection) new URL(pastedLink).openConnection()).getResponseCode();
    }

    public Object thumbnail(String imageLink) throws Exception {
        // ruleid: vygl.java.ssrf.ssrf
        return ImageIO.read(new URL(imageLink));
    }

    public Socket rawConnect(String hostName, int port) throws Exception {
        // ruleid: vygl.java.ssrf.ssrf
        InetSocketAddress endpoint = new InetSocketAddress(hostName, port);
        // ruleid: vygl.java.ssrf.ssrf
        Socket direct = new Socket(hostName, port);
        direct.close();
        Socket viaAddress = new Socket();
        viaAddress.connect(endpoint);
        return viaAddress;
    }

    public String fetchWithClient(String pastedLink) throws Exception {
        // ruleid: vygl.java.ssrf.ssrf
        HttpRequest lookup = HttpRequest.newBuilder().uri(URI.create(pastedLink)).GET().build();
        // ruleid: vygl.java.ssrf.ssrf
        return http.send(lookup, HttpResponse.BodyHandlers.ofString()).body();
    }

    // Destinations fixed at build time.
    public InputStream fetchStatusPage() throws Exception {
        // ok: vygl.java.ssrf.ssrf
        return new URL("https://status.previews.test/health").openStream();
    }

    public Socket connectToCache(int port) throws Exception {
        // ok: vygl.java.ssrf.ssrf
        InetSocketAddress cacheNode = new InetSocketAddress("cache.previews.test", port);
        // ok: vygl.java.ssrf.ssrf
        Socket cache = new Socket("cache.previews.test", 11211);
        cache.setSoTimeout(cacheNode.getPort());
        return cache;
    }

    public HttpRequest robotsRequest() {
        // ok: vygl.java.ssrf.ssrf
        return HttpRequest.newBuilder().uri(URI.create("https://previews.test/robots.txt")).build();
    }
}
