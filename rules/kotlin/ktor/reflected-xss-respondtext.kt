import io.ktor.http.*
import io.ktor.server.application.*
import io.ktor.server.request.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.htmlRoutes() {
    get("/hello") {
        val name = call.request.queryParameters["name"]
        // ruleid: vygl.kotlin.ktor.reflected-xss-respondtext
        call.respondText("<h1>Hello $name</h1>", ContentType.Text.Html)
    }

    get("/greet") {
        val who = call.parameters["who"]
        // ruleid: vygl.kotlin.ktor.reflected-xss-respondtext
        call.respondText(text = "<p>$who</p>", contentType = ContentType.Text.Html)
    }

    get("/header") {
        val ua = call.request.headers["X-Name"]
        // ruleid: vygl.kotlin.ktor.reflected-xss-respondtext
        call.respondText("<div>$ua</div>", ContentType.Text.Html)
    }

    get("/cookie") {
        val c = call.request.cookies["pref"]
        // ruleid: vygl.kotlin.ktor.reflected-xss-respondtext
        call.respondText("<span>$c</span>", ContentType.Text.Html)
    }

    post("/body") {
        val body = call.receiveText()
        // ruleid: vygl.kotlin.ktor.reflected-xss-respondtext
        call.respondText("<article>$body</article>", ContentType.Text.Html)
    }

    get("/path") {
        val p = call.request.path()
        // ruleid: vygl.kotlin.ktor.reflected-xss-respondtext
        call.respondBytes("<b>$p</b>".toByteArray(), ContentType.Text.Html)
    }

    get("/xhtml") {
        val name = call.request.queryParameters["name"]
        // ruleid: vygl.kotlin.ktor.reflected-xss-respondtext
        call.respondText("<x>$name</x>", ContentType.Application.Xhtml)
    }

    get("/plain") {
        val name = call.request.queryParameters["name"]
        // ok: vygl.kotlin.ktor.reflected-xss-respondtext
        call.respondText("Hello $name", ContentType.Text.Plain)
    }

    get("/escaped") {
        val name = call.request.queryParameters["name"]?.escapeHTML()
        // ok: vygl.kotlin.ktor.reflected-xss-respondtext
        call.respondText("<h1>$name</h1>", ContentType.Text.Html)
    }

    get("/static") {
        // ok: vygl.kotlin.ktor.reflected-xss-respondtext
        call.respondText("<h1>Welcome</h1>", ContentType.Text.Html)
    }
}
