import io.ktor.server.application.ApplicationCall
import io.ktor.server.request.receive
import io.ktor.server.request.receiveText
import io.ktor.server.sessions.sessions
import io.ktor.server.sessions.set

data class UserSession(val name: String)

suspend fun fromQueryParam(call: ApplicationCall) {
    val name = call.request.queryParameters["name"] ?: ""
    // ruleid: vygl.kotlin.trustbound.ktor-session-trust-boundary
    call.sessions.set(UserSession(name))
}

suspend fun fromPathParam(call: ApplicationCall) {
    val id = call.parameters["id"] ?: ""
    // ruleid: vygl.kotlin.trustbound.ktor-session-trust-boundary
    call.sessions.set(UserSession(id))
}

suspend fun fromHeader(call: ApplicationCall) {
    val role = call.request.header("X-Role") ?: ""
    // ruleid: vygl.kotlin.trustbound.ktor-session-trust-boundary
    call.sessions.set(UserSession(role))
}

suspend fun fromCookie(call: ApplicationCall) {
    val pref = call.request.cookies["pref"] ?: ""
    // ruleid: vygl.kotlin.trustbound.ktor-session-trust-boundary
    call.sessions.set(UserSession(pref))
}

suspend fun fromBody(call: ApplicationCall) {
    val body = call.receiveText()
    // ruleid: vygl.kotlin.trustbound.ktor-session-trust-boundary
    call.sessions.set(UserSession(body))
}

// ok: vygl.kotlin.trustbound.ktor-session-trust-boundary
suspend fun validatedBeforeStore(call: ApplicationCall) {
    val raw = call.request.queryParameters["count"] ?: "0"
    val count = raw.toIntOrNull() ?: 0
    call.sessions.set(UserSession(count.toString()))
}

// ok: vygl.kotlin.trustbound.ktor-session-trust-boundary
suspend fun constantSession(call: ApplicationCall) {
    call.sessions.set(UserSession("anonymous"))
}
