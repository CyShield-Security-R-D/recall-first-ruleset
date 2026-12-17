import javax.servlet.http.HttpServletRequest
import okhttp3.HttpUrl.Companion.toHttpUrl
import okhttp3.OkHttpClient
import okhttp3.Request

fun fetchBuilder(req: HttpServletRequest, client: OkHttpClient) {
    val target = req.getParameter("url")
    // ruleid: vygl.kotlin.kotlin-stdlib.ssrf-okhttp
    val request = Request.Builder().url(target).build()
    client.newCall(request).execute()
}

// Same accessor name on a receiver that is not a servlet request: not request data.
fun fetchBuilderOtherReceiverType(req: LocalSettings, client: OkHttpClient) {
    val target = req.getParameter("url")
    // ok: vygl.kotlin.kotlin-stdlib.ssrf-okhttp
    val request = Request.Builder().url(target).build()
    client.newCall(request).execute()
}

fun fetchHeader(req: HttpServletRequest, client: OkHttpClient) {
    val target = req.getHeader("X-Target")
    val builder = Request.Builder()
    // ruleid: vygl.kotlin.kotlin-stdlib.ssrf-okhttp
    builder.url(target)
    client.newCall(builder.build()).execute()
}

fun fetchExtension(req: HttpServletRequest, client: OkHttpClient) {
    val target = req.getQueryString()
    // ruleid: vygl.kotlin.kotlin-stdlib.ssrf-okhttp
    val httpUrl = target.toHttpUrl()
    // ruleid: vygl.kotlin.kotlin-stdlib.ssrf-okhttp
    val request = Request.Builder().url(httpUrl).build()
    client.newCall(request).execute()
}

fun safeConstant(client: OkHttpClient) {
    // ok: vygl.kotlin.kotlin-stdlib.ssrf-okhttp
    val request = Request.Builder().url("https://api.internal/health").build()
    client.newCall(request).execute()
}

fun safeAllowlisted(req: HttpServletRequest, client: OkHttpClient) {
    val target = req.getParameter("url")
    if (!isAllowedHost(target)) return
    // ok: vygl.kotlin.kotlin-stdlib.ssrf-okhttp
    val request = Request.Builder().url("https://api.internal/").build()
    client.newCall(request).execute()
}

fun isAllowedHost(u: String): Boolean = u.startsWith("https://api.internal/")
