import io.ktor.server.application.*
import io.ktor.server.sessions.*

data class UserSession(val id: String)

fun Application.configureSessionsInsecure() {
    install(Sessions) {
        // ruleid: vygl.kotlin.ktor.session-no-transform
        cookie<UserSession>("user_session") {
            cookie.path = "/"
            cookie.maxAgeInSeconds = 3600
        }
    }
}

fun Application.configureSessionsSecure(encryptKey: ByteArray, signKey: ByteArray) {
    install(Sessions) {
        // ok: vygl.kotlin.ktor.session-no-transform
        cookie<UserSession>("user_session") {
            cookie.path = "/"
            cookie.secure = true
            transform(SessionTransportTransformerEncrypt(encryptKey, signKey))
        }
    }
}
