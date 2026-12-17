import io.ktor.server.application.*
import io.ktor.server.request.*
import io.ktor.server.response.*
import io.ktor.server.routing.*
import io.ktor.http.content.*
import java.io.File
import java.io.FileInputStream
import java.io.RandomAccessFile
import java.nio.file.Paths
import java.nio.file.Path
import java.nio.file.Files

fun Route.fileRoutes() {
    get("/download") {
        val name = call.request.queryParameters["file"]
        // ruleid: vygl.kotlin.ktor.path-traversal
        call.respondFile(File("/var/data/" + name))
    }

    get("/serve") {
        val rel = call.parameters["rel"]
        // ruleid: vygl.kotlin.ktor.path-traversal
        call.respondFile(File("/srv"), rel!!)
    }

    get("/localfilecontent") {
        val name = call.parameters["file"]
        // ruleid: vygl.kotlin.ktor.path-traversal
        call.respond(LocalFileContent(File("/var/data/" + name)))
    }

    get("/read") {
        val p = call.parameters["path"]
        // ruleid: vygl.kotlin.ktor.path-traversal
        val path = Paths.get(p)
    }

    get("/pathof") {
        val p = call.parameters["path"]
        // ruleid: vygl.kotlin.ktor.path-traversal
        val path = Path.of(p)
    }

    get("/fileinputstream") {
        val name = call.request.queryParameters["file"]
        // ruleid: vygl.kotlin.ktor.path-traversal
        val s = FileInputStream(name)
    }

    get("/randomaccess") {
        val name = call.parameters["file"]
        // ruleid: vygl.kotlin.ktor.path-traversal
        val raf = RandomAccessFile(name, "r")
    }

    get("/nio-readallbytes") {
        val name = call.parameters["file"]
        // ruleid: vygl.kotlin.ktor.path-traversal
        val bytes = Files.readAllBytes(Paths.get(name))
    }

    get("/nio-write") {
        val name = call.parameters["file"]
        // ruleid: vygl.kotlin.ktor.path-traversal
        Files.write(Paths.get(name), byteArrayOf())
    }

    post("/upload") {
        val name = call.receiveText()
        // ruleid: vygl.kotlin.ktor.path-traversal
        File("/uploads/" + name).writeText("data")
    }

    get("/readtext") {
        val name = call.parameters["file"]
        // ruleid: vygl.kotlin.ktor.path-traversal
        val content = File("/var/data/" + name).readText()
    }

    get("/header") {
        val name = call.request.header("X-File")
        // ruleid: vygl.kotlin.ktor.path-traversal
        File(name!!).readBytes()
    }

    get("/safe") {
        // ok: vygl.kotlin.ktor.path-traversal
        call.respondFile(File("/srv/static/index.html"))
    }
}
