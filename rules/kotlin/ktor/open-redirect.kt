import io.ktor.server.application.*
import io.ktor.server.request.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.redirectRoutes() {
    get("/go") {
        val next = call.request.queryParameters["next"]
        // ruleid: vygl.kotlin.ktor.open-redirect
        call.respondRedirect(next!!)
    }

    get("/login-return") {
        val ret = call.parameters["return"]
        // ruleid: vygl.kotlin.ktor.open-redirect
        call.respondRedirect(url = ret!!, permanent = false)
    }

    get("/home") {
        // ok: vygl.kotlin.ktor.open-redirect
        call.respondRedirect("/dashboard")
    }
}
