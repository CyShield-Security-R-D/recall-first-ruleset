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

// set(...) on a collection is not a session write.
suspend fun listSetIsNotSession(call: ApplicationCall, recent: MutableList<String>) {
    val q = call.request.queryParameters["q"] ?: ""
    // ok: vygl.kotlin.trustbound.ktor-session-trust-boundary
    recent.set(0, q)
}

suspend fun sessionsAlias(call: ApplicationCall) {
    val q = call.request.queryParameters["q"] ?: ""
    val sessions = call.sessions
    // ruleid: vygl.kotlin.trustbound.ktor-session-trust-boundary
    sessions.set(UserSession(q))
}

// The sessions feature under an uninformative name is bound by where it came from or its type.
suspend fun sessionsUnnamed(call: ApplicationCall, store: CurrentSession) {
    val q = call.request.queryParameters["q"] ?: ""
    val s = call.sessions
    // ruleid: vygl.kotlin.trustbound.ktor-session-trust-boundary
    s.set(UserSession(q))
    // ruleid: vygl.kotlin.trustbound.ktor-session-trust-boundary
    store.set(UserSession(q))
}
