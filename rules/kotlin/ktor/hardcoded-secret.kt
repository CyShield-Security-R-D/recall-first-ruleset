import com.auth0.jwt.algorithms.Algorithm
import io.ktor.server.application.*

fun Application.configureJwt() {
    // ruleid: vygl.kotlin.ktor.hardcoded-secret
    val jwtSecret = "super-secret-signing-key-1234"

    // ruleid: vygl.kotlin.ktor.hardcoded-secret
    val algorithm = Algorithm.HMAC256("hardcoded-hmac-secret")

    // ok: vygl.kotlin.ktor.hardcoded-secret
    val realSecret = System.getenv("JWT_SECRET")

    // ok: vygl.kotlin.ktor.hardcoded-secret
    val verifier = Algorithm.HMAC256(System.getenv("JWT_SECRET"))
}
