import io.ktor.server.application.*
import io.ktor.server.sessions.*

data class AuthSession(val token: String)

fun Application.configureCookieFlags(key: ByteArray, sign: ByteArray) {
    install(Sessions) {
        cookie<AuthSession>("auth") {
            // ruleid: vygl.kotlin.ktor.session-cookie-insecure-flags
            cookie.secure = false
            // ruleid: vygl.kotlin.ktor.session-cookie-insecure-flags
            cookie.httpOnly = false
            transform(SessionTransportTransformerEncrypt(key, sign))
        }
    }
}

fun Application.configureCookieFlagsSafe(key: ByteArray, sign: ByteArray) {
    install(Sessions) {
        cookie<AuthSession>("auth") {
            // ok: vygl.kotlin.ktor.session-cookie-insecure-flags
            cookie.secure = true
            cookie.httpOnly = true
            transform(SessionTransportTransformerEncrypt(key, sign))
        }
    }
}
