import io.ktor.server.application.*
import io.ktor.server.request.*
import io.ktor.server.routing.*

fun Route.opsRoutes() {
    get("/ping") {
        val host = call.request.queryParameters["host"]
        // ruleid: vygl.kotlin.ktor.command-injection
        Runtime.getRuntime().exec("ping -c 1 $host")
    }

    get("/run") {
        val cmd = call.parameters["cmd"]
        // ruleid: vygl.kotlin.ktor.command-injection
        ProcessBuilder("sh", "-c", cmd).start()
    }

    post("/exec") {
        val body = call.receiveText()
        val pb = ProcessBuilder()
        // ruleid: vygl.kotlin.ktor.command-injection
        pb.command("bash", "-c", body)
        pb.start()
    }

    get("/header") {
        val arg = call.request.headers["X-Arg"]
        // ruleid: vygl.kotlin.ktor.command-injection
        Runtime.getRuntime().exec(arrayOf("sh", "-c", arg))
    }

    get("/path") {
        val p = call.request.path()
        // ruleid: vygl.kotlin.ktor.command-injection
        ProcessBuilder("sh", "-c", "ls $p").start()
    }

    get("/commons") {
        val arg = call.parameters["arg"]
        // ruleid: vygl.kotlin.ktor.command-injection
        val cl = CommandLine.parse("tar xf $arg")
    }

    get("/ztexec") {
        val arg = call.queryParameters["arg"]
        // ruleid: vygl.kotlin.ktor.command-injection
        ProcessExecutor().command("sh", "-c", arg).execute()
    }

    get("/kprocess") {
        val arg = call.parameters["arg"]
        // ruleid: vygl.kotlin.ktor.command-injection
        process("sh", "-c", arg)
    }

    get("/stringexec") {
        val cmd = call.parameters["cmd"]
        // ruleid: vygl.kotlin.ktor.command-injection
        cmd.execute()
    }

    get("/safe") {
        // ok: vygl.kotlin.ktor.command-injection
        ProcessBuilder("ls", "-la").start()
    }
}
