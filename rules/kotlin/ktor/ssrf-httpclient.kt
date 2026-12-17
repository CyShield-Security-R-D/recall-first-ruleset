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
}
