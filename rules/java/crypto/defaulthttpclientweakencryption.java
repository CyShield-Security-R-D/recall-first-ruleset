package weather.client;

import org.apache.http.client.HttpClient;
import org.apache.http.impl.client.*;
import org.apache.http.params.BasicHttpParams;

public class ForecastFetcher {

    HttpClient legacyClient() {
        // ruleid: vygl.java.crypto.defaulthttpclientweakencryption
        HttpClient plain = new DefaultHttpClient();
        return plain;
    }

    HttpClient tunedLegacyClient() {
        BasicHttpParams tuning = new BasicHttpParams();
        // ruleid: vygl.java.crypto.defaulthttpclientweakencryption
        return new org.apache.http.impl.client.DefaultHttpClient(tuning);
    }

    HttpClient jvmDefaultsClient() {
        // ok: vygl.java.crypto.defaulthttpclientweakencryption
        return new SystemDefaultHttpClient();
    }

    HttpClient builderClient() {
        // ok: vygl.java.crypto.defaulthttpclientweakencryption
        CloseableHttpClient modern = HttpClients.custom().useSystemProperties().build();
        return modern;
    }

    java.net.http.HttpClient jdkClient() {
        // ok: vygl.java.crypto.defaulthttpclientweakencryption
        return java.net.http.HttpClient.newHttpClient();
    }
}
