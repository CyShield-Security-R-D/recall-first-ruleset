package ssrf;

import javax.servlet.http.HttpServletRequest;
import okhttp3.OkHttpClient;
import okhttp3.Request;
import okhttp3.HttpUrl;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;

public class okhttp_ssrf {

    private final OkHttpClient client = new OkHttpClient();

    public void fetchUrl(HttpServletRequest req) throws Exception {
        String url = req.getParameter("url");
        // ruleid: vygl.java.ssrf.okhttp-ssrf
        Request request = new Request.Builder().url(url).build();
        client.newCall(request).execute();
    }

    public void fetchHeader(HttpServletRequest req) throws Exception {
        String url = req.getHeader("X-Target");
        // ruleid: vygl.java.ssrf.okhttp-ssrf
        Request request = new Request.Builder().url(url).build();
        client.newCall(request).enqueue(null);
    }

    public void fetchParse(HttpServletRequest req) throws Exception {
        String url = req.getParameter("url");
        // ruleid: vygl.java.ssrf.okhttp-ssrf
        HttpUrl parsed = HttpUrl.parse(url);
        // ruleid: vygl.java.ssrf.okhttp-ssrf
        client.newCall(new Request.Builder().url(parsed).build()).execute();
    }

    @GetMapping("/spring-fetch")
    public void fetchSpring(@RequestParam String url) throws Exception {
        // ruleid: vygl.java.ssrf.okhttp-ssrf
        Request request = new Request.Builder().url(url).build();
        client.newCall(request).execute();
    }

    public void safe() throws Exception {
        // ok: vygl.java.ssrf.okhttp-ssrf
        Request request = new Request.Builder().url("https://api.internal/health").build();
        client.newCall(request).execute();
    }
}
