import io.ktor.http.*
import io.ktor.server.application.*
import io.ktor.server.plugins.statuspages.*
import io.ktor.server.response.*

fun Application.configureStatusPagesLeaky() {
    install(StatusPages) {
        exception<Throwable> { call, cause ->
            // ruleid: vygl.kotlin.ktor.stacktrace-disclosure
            call.respondText(cause.stackTraceToString(), status = HttpStatusCode.InternalServerError)
        }
        exception<IllegalArgumentException> { call, cause ->
            // ruleid: vygl.kotlin.ktor.stacktrace-disclosure
            call.respondText(cause.message, status = HttpStatusCode.BadRequest)
        }
    }
}

fun Application.configureStatusPagesSafe(logger: org.slf4j.Logger) {
    install(StatusPages) {
        exception<Throwable> { call, cause ->
            logger.error("unhandled", cause)
            // ok: vygl.kotlin.ktor.stacktrace-disclosure
            call.respondText("Internal server error", status = HttpStatusCode.InternalServerError)
        }
    }
}
