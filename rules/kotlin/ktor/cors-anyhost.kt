import io.ktor.server.application.*
import io.ktor.server.plugins.cors.routing.*

fun Application.configureCorsInsecure() {
    install(CORS) {
        allowCredentials = true
        // ruleid: vygl.kotlin.ktor.cors-anyhost
        anyHost()
    }
}

fun Application.configureCorsSafe() {
    install(CORS) {
        allowCredentials = true
        // ok: vygl.kotlin.ktor.cors-anyhost
        allowHost("app.example.com", schemes = listOf("https"))
    }
}
