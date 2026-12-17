import io.ktor.server.application.*
import io.ktor.server.request.*
import io.ktor.server.routing.*
import java.io.ObjectInputStream

fun Route.importRoutes() {
    post("/import") {
        val stream = call.receiveStream()
        // ruleid: vygl.kotlin.ktor.insecure-deserialization
        val obj = ObjectInputStream(stream).readObject()
    }

    post("/restore") {
        val bytes = call.receiveText().toByteArray()
        // ruleid: vygl.kotlin.ktor.insecure-deserialization
        val ois = ObjectInputStream(bytes.inputStream())
        ois.readObject()
    }

    post("/safe") {
        // ok: vygl.kotlin.ktor.insecure-deserialization
        val dto = call.receive<Map<String, String>>()
    }
}
