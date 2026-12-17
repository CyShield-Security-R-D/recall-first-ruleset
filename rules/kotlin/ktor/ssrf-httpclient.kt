import io.ktor.client.*
import io.ktor.client.request.*
import io.ktor.client.request.forms.*
import io.ktor.http.*
import io.ktor.server.application.*
import io.ktor.server.request.*
import io.ktor.server.routing.*

fun Route.proxyRoutes(client: HttpClient) {
    get("/fetch") {
        val target = call.request.queryParameters["url"]
        // ruleid: vygl.kotlin.ktor.ssrf-httpclient
        val resp = client.get(target!!)
    }

    get("/preview") {
        val u = call.parameters["u"]
        // ruleid: vygl.kotlin.ktor.ssrf-httpclient
        client.request(u!!)
    }

    post("/relay") {
        val dest = call.receiveText()
        // ruleid: vygl.kotlin.ktor.ssrf-httpclient
        client.post(dest)
    }

    put("/sink") {
        val dest = call.parameters["d"]!!
        // ruleid: vygl.kotlin.ktor.ssrf-httpclient
        client.put(dest)
    }

    get("/head") {
        val dest = call.request.queryParameters.getOrFail("h")
        // ruleid: vygl.kotlin.ktor.ssrf-httpclient
        client.head(dest)
    }

    post("/form") {
        val dest = call.receiveParameters()["url"]!!
        // ruleid: vygl.kotlin.ktor.ssrf-httpclient
        client.submitForm(dest, parametersOf("a", "b"))
    }

    get("/dsl") {
        val dest = call.parameters["u"]!!
        val builder = HttpRequestBuilder()
        // ruleid: vygl.kotlin.ktor.ssrf-httpclient
        builder.url(dest)
        client.request(builder)
    }

    get("/safe") {
        // ok: vygl.kotlin.ktor.ssrf-httpclient
        client.get("https://api.internal.example.com/health")
    }

    // get / put / delete on a map, cache or repository are not outbound HTTP requests.
    get("/not-http") {
        val key = call.request.queryParameters["key"] ?: ""
        val settings = HashMap<String, String>()
        // ok: vygl.kotlin.ktor.ssrf-httpclient
        val v = settings.get(key)
        // ok: vygl.kotlin.ktor.ssrf-httpclient
        settings.put(key, "seen")
        // ok: vygl.kotlin.ktor.ssrf-httpclient
        userRepository.delete(key)
        call.respondText(v ?: "")
    }

    // An HttpClient whose variable name says nothing: bound by its construction ...
    get("/unnamed-client") {
        val target = call.request.queryParameters["url"] ?: ""
        val c = HttpClient()
        // ruleid: vygl.kotlin.ktor.ssrf-httpclient
        c.get(target)
    }

    // ... or as the implicit receiver of HttpClient(...).use { }.
    get("/scoped-client") {
        val target = call.request.queryParameters["url"] ?: ""
        // ruleid: vygl.kotlin.ktor.ssrf-httpclient
        HttpClient().use { it.get(target) }
    }
}

// A parameter typed HttpClient is bound by its declared type whatever it is called.
fun Route.typedRoutes(web: HttpClient) {
    get("/typed-client") {
        val target = call.request.queryParameters["url"] ?: ""
        // ruleid: vygl.kotlin.ktor.ssrf-httpclient
        web.post(target)
    }
}

// The client as a named lambda parameter of use { }.
fun Route.namedUseRoutes() {
    get("/named-use") {
        val target = call.request.queryParameters["url"] ?: ""
        // ruleid: vygl.kotlin.ktor.ssrf-httpclient
        HttpClient().use { c -> c.get(target) }
    }
}
