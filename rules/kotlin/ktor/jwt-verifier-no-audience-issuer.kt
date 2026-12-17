import com.auth0.jwt.JWT
import com.auth0.jwt.algorithms.Algorithm

fun buildVerifierWeak(algorithm: Algorithm) =
    // ruleid: vygl.kotlin.ktor.jwt-verifier-no-audience-issuer
    JWT.require(algorithm).build()

fun buildVerifierStrong(algorithm: Algorithm) =
    // ok: vygl.kotlin.ktor.jwt-verifier-no-audience-issuer
    JWT.require(algorithm)
        .withIssuer("https://issuer.example.com")
        .withAudience("ktor-app")
        .build()
