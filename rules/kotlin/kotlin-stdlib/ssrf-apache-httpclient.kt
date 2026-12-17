import javax.servlet.http.HttpServletRequest
import org.apache.hc.client5.http.classic.methods.HttpGet
import org.apache.hc.client5.http.classic.methods.HttpPost
import org.apache.hc.client5.http.impl.classic.CloseableHttpClient
import org.apache.hc.core5.net.URIBuilder

fun fetchGet(req: HttpServletRequest, client: CloseableHttpClient) {
    val target = req.getParameter("url")
    // ruleid: vygl.kotlin.kotlin-stdlib.ssrf-apache-httpclient
    val get = HttpGet(target)
    // ruleid: vygl.kotlin.kotlin-stdlib.ssrf-apache-httpclient
    client.execute(get)
}

// Same accessor name on a receiver that is not a servlet request: not request data.
fun fetchGetOtherReceiverType(req: LocalSettings, client: CloseableHttpClient) {
    val target = req.getParameter("url")
    // ok: vygl.kotlin.kotlin-stdlib.ssrf-apache-httpclient
    val get = HttpGet(target)
    // ok: vygl.kotlin.kotlin-stdlib.ssrf-apache-httpclient
    client.execute(get)
}

fun fetchPost(req: HttpServletRequest, client: CloseableHttpClient) {
    val target = req.getHeader("X-Target")
    // ruleid: vygl.kotlin.kotlin-stdlib.ssrf-apache-httpclient
    val post = HttpPost(target)
    // ruleid: vygl.kotlin.kotlin-stdlib.ssrf-apache-httpclient
    client.execute(post)
}

fun fetchUriBuilder(req: HttpServletRequest, client: CloseableHttpClient) {
    val host = req.getQueryString()
    // ruleid: vygl.kotlin.kotlin-stdlib.ssrf-apache-httpclient
    val uri = URIBuilder(host).build()
    // ruleid: vygl.kotlin.kotlin-stdlib.ssrf-apache-httpclient
    client.execute(HttpGet(uri))
}

fun safeConstant(client: CloseableHttpClient) {
    // ok: vygl.kotlin.kotlin-stdlib.ssrf-apache-httpclient
    val get = HttpGet("https://api.internal/health")
    client.execute(get)
}

fun safeAllowlisted(req: HttpServletRequest, client: CloseableHttpClient) {
    val target = req.getParameter("url")
    if (!isAllowedHost(target)) return
    // ok: vygl.kotlin.kotlin-stdlib.ssrf-apache-httpclient
    val get = HttpGet("https://api.internal/")
    client.execute(get)
}

fun isAllowedHost(u: String): Boolean = u.startsWith("https://api.internal/")
