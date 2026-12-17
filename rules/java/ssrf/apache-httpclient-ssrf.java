package ssrf;

import javax.servlet.http.HttpServletRequest;
import org.apache.http.client.methods.HttpGet;
import org.apache.http.client.methods.HttpPost;
import org.apache.http.client.methods.RequestBuilder;
import org.apache.http.HttpHost;
import org.apache.http.impl.client.CloseableHttpClient;
import org.apache.http.impl.client.HttpClients;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;

public class apache_httpclient_ssrf {

    public void fetchGet(HttpServletRequest req) throws Exception {
        String url = req.getParameter("url");
        CloseableHttpClient client = HttpClients.createDefault();
        // ruleid: vygl.java.ssrf.apache-httpclient-ssrf
        HttpGet get = new HttpGet(url);
        client.execute(get);
    }

    public void fetchPost(HttpServletRequest req) throws Exception {
        String url = req.getHeader("X-Target");
        CloseableHttpClient client = HttpClients.createDefault();
        // ruleid: vygl.java.ssrf.apache-httpclient-ssrf
        HttpPost post = new HttpPost(url);
        client.execute(post);
    }

    public void fetchHost(HttpServletRequest req) throws Exception {
        String host = req.getParameter("host");
        // ruleid: vygl.java.ssrf.apache-httpclient-ssrf
        HttpHost target = new HttpHost(host);
        HttpClients.createDefault().execute(target, new HttpGet("/"));
    }

    public void fetchBuilder(HttpServletRequest req) throws Exception {
        String url = req.getParameter("url");
        // ruleid: vygl.java.ssrf.apache-httpclient-ssrf
        RequestBuilder.get(url).build();
    }

    @GetMapping("/spring-fetch")
    public void fetchSpring(@RequestParam String url) throws Exception {
        CloseableHttpClient client = HttpClients.createDefault();
        // ruleid: vygl.java.ssrf.apache-httpclient-ssrf
        client.execute(new HttpGet(url));
    }

    public void safe() throws Exception {
        CloseableHttpClient client = HttpClients.createDefault();
        // ok: vygl.java.ssrf.apache-httpclient-ssrf
        client.execute(new HttpGet("https://api.internal/health"));
    }
}
