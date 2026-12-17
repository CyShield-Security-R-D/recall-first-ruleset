package rates.fetch;

import org.apache.http.client.*;
import org.apache.http.impl.client.*;

public class ExchangeRateDownloader {

    HttpClient oldStyle() {
        // ruleid: vygl.java.crypto.weaktlsprotocoldefaulthttpclient
        HttpClient downloader = new org.apache.http.impl.client.DefaultHttpClient();
        return downloader;
    }

    void oldStyleField(Holder holder) {
        // ruleid: vygl.java.crypto.weaktlsprotocoldefaulthttpclient
        holder.client = new org.apache.http.impl.client.DefaultHttpClient();
    }

    HttpClient pooled() {
        // ok: vygl.java.crypto.weaktlsprotocoldefaulthttpclient
        CloseableHttpClient downloader = HttpClients.createSystem();
        return downloader;
    }

    HttpClient minimal() {
        // ok: vygl.java.crypto.weaktlsprotocoldefaulthttpclient
        return HttpClients.createMinimal();
    }

    static class Holder {
        HttpClient client;
    }
}
