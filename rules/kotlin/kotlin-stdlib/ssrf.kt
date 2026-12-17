import java.net.URI
import java.net.URL
import java.net.http.HttpClient
import java.net.http.HttpRequest
import java.net.http.HttpResponse
import javax.servlet.http.HttpServletRequest

fun fetchUrl(req: HttpServletRequest) {
    val target = req.getParameter("url")
    // ruleid: vygl.kotlin.kotlin-stdlib.ssrf
    val conn = URL(target).openConnection()
    conn.connect()
}

// Same accessor name on a receiver that is not a servlet request: not request data.
fun fetchUrlOtherReceiverType(req: LocalSettings) {
    val target = req.getParameter("url")
    // ok: vygl.kotlin.kotlin-stdlib.ssrf
    val conn = URL(target).openConnection()
    conn.connect()
}

fun fetchStream(req: HttpServletRequest) {
    val target = req.getHeader("X-Callback")
    // ruleid: vygl.kotlin.kotlin-stdlib.ssrf
    URL(target).openStream().use { it.readBytes() }
}

fun fetchReadText(req: HttpServletRequest) {
    val target = req.getQueryString()
    // ruleid: vygl.kotlin.kotlin-stdlib.ssrf
    val body = URL(target).readText()
}

fun fetchConcat(req: HttpServletRequest) {
    val host = req.getParameter("host")
    // ruleid: vygl.kotlin.kotlin-stdlib.ssrf
    val conn = URL("http://" + host + "/status").openConnection()
}

fun fetchViaUri(req: HttpServletRequest) {
    val target = req.getHeader("X-Target")
    // ruleid: vygl.kotlin.kotlin-stdlib.ssrf
    val conn = URI.create(target).toURL().openConnection()
}

fun fetchHttpClient(req: HttpServletRequest) {
    val target = req.getParameter("u")
    val client = HttpClient.newHttpClient()
    // ruleid: vygl.kotlin.kotlin-stdlib.ssrf
    val request = HttpRequest.newBuilder(URI.create(target)).build()
    // ruleid: vygl.kotlin.kotlin-stdlib.ssrf
    client.send(request, HttpResponse.BodyHandlers.ofString())
}

fun fetchHttpClientUri(req: HttpServletRequest) {
    val target = req.getParameter("u")
    val client = HttpClient.newHttpClient()
    // ruleid: vygl.kotlin.kotlin-stdlib.ssrf
    val request = HttpRequest.newBuilder().uri(URI.create(target)).build()
    // ruleid: vygl.kotlin.kotlin-stdlib.ssrf
    client.sendAsync(request, HttpResponse.BodyHandlers.ofString())
}

fun safeConstant() {
    // ok: vygl.kotlin.kotlin-stdlib.ssrf
    val conn = URL("https://api.internal/health").openConnection()
}

fun safeAllowlisted(req: HttpServletRequest) {
    val target = req.getParameter("url")
    if (!isAllowedHost(target)) return
    // ok: vygl.kotlin.kotlin-stdlib.ssrf
    val conn = URL("https://api.internal/").openConnection()
}

fun isAllowedHost(u: String): Boolean = u.startsWith("https://api.internal/")
