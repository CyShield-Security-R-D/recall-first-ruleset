import io.ktor.server.application.*
import io.ktor.server.auth.*
import io.ktor.server.auth.jwt.*

fun Application.configureJwtMissingValidate(verifier: com.auth0.jwt.interfaces.JWTVerifier) {
    install(Authentication) {
        // ruleid: vygl.kotlin.ktor.jwt-no-validate
        jwt("auth-jwt") {
            realm = "ktor app"
            verifier(verifier)
        }
    }
}

fun Application.configureJwtWithValidate(verifier: com.auth0.jwt.interfaces.JWTVerifier) {
    install(Authentication) {
        // ok: vygl.kotlin.ktor.jwt-no-validate
        jwt("auth-jwt") {
            realm = "ktor app"
            verifier(verifier)
            validate { credential ->
                if (credential.payload.getClaim("uid").asString() != null) {
                    JWTPrincipal(credential.payload)
                } else null
            }
        }
    }
}
