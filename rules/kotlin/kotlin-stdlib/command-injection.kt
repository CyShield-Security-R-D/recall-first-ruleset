import javax.servlet.http.HttpServletRequest

fun runExecString(req: HttpServletRequest) {
    val host = req.getParameter("host")
    // ruleid: vygl.kotlin.kotlin-stdlib.command-injection
    Runtime.getRuntime().exec("ping -c 1 " + host)
}

// Same accessor name on a receiver that is not a servlet request: not request data.
fun runExecStringOtherReceiverType(req: LocalSettings) {
    val host = req.getParameter("host")
    // ok: vygl.kotlin.kotlin-stdlib.command-injection
    Runtime.getRuntime().exec("ping -c 1 " + host)
}

fun runExecArray(req: HttpServletRequest) {
    val cmd = req.getHeader("X-Cmd")
    val rt = Runtime.getRuntime()
    // ruleid: vygl.kotlin.kotlin-stdlib.command-injection
    rt.exec(arrayOf("sh", "-c", cmd))
}

fun runExecEnvp(req: HttpServletRequest) {
    val arg = req.getParameter("arg")
    // ruleid: vygl.kotlin.kotlin-stdlib.command-injection
    Runtime.getRuntime().exec(arrayOf("sh", "-c", arg), arrayOf("PATH=/bin"))
}

fun runBuilderCtor(req: HttpServletRequest) {
    val arg = req.getParameter("arg")
    // ruleid: vygl.kotlin.kotlin-stdlib.command-injection
    val proc = ProcessBuilder("sh", "-c", "tar xf $arg").start()
}

fun runBuilderCommand(req: HttpServletRequest) {
    val arg = req.getHeader("X-Arg")
    val pb = ProcessBuilder()
    // ruleid: vygl.kotlin.kotlin-stdlib.command-injection
    pb.command("bash", "-c", arg)
    pb.start()
}

fun runBuilderList(req: HttpServletRequest) {
    val arg = req.getParameter("arg")
    val parts = listOf("sh", "-c", arg)
    // ruleid: vygl.kotlin.kotlin-stdlib.command-injection
    ProcessBuilder(parts).start()
}

fun runFromStdin() {
    val line = readLine()
    // ruleid: vygl.kotlin.kotlin-stdlib.command-injection
    Runtime.getRuntime().exec(line)
}

fun runFromEnv() {
    val cmd = System.getenv("USER_CMD")
    // ruleid: vygl.kotlin.kotlin-stdlib.command-injection
    Runtime.getRuntime().exec(cmd)
}

fun runCommonsExec(req: HttpServletRequest) {
    val arg = req.getParameter("arg")
    // ruleid: vygl.kotlin.kotlin-stdlib.command-injection
    val cl = CommandLine.parse("tar xf $arg")
    val executor = DefaultExecutor()
    // ruleid: vygl.kotlin.kotlin-stdlib.command-injection
    executor.execute(cl)
}

fun runCommonsAddArg(req: HttpServletRequest) {
    val arg = req.getParameter("arg")
    val cl = CommandLine("tar")
    // ruleid: vygl.kotlin.kotlin-stdlib.command-injection
    cl.addArgument(arg)
}

fun runZtExec(req: HttpServletRequest) {
    val arg = req.getHeader("X-Arg")
    // ruleid: vygl.kotlin.kotlin-stdlib.command-injection
    ProcessExecutor().command("sh", "-c", arg).execute()
}

fun runKotlinProcess(req: HttpServletRequest) {
    val arg = req.getParameter("arg")
    // ruleid: vygl.kotlin.kotlin-stdlib.command-injection
    process("sh", "-c", arg)
}

fun runStringExecute(req: HttpServletRequest) {
    val cmd = req.getParameter("cmd")
    // ruleid: vygl.kotlin.kotlin-stdlib.command-injection
    cmd.execute()
}

fun runStringExtension(req: HttpServletRequest) {
    val cmd = req.getHeader("X-Cmd")
    // ruleid: vygl.kotlin.kotlin-stdlib.command-injection
    cmd.runCommand()
}

fun safeConstant() {
    // ok: vygl.kotlin.kotlin-stdlib.command-injection
    Runtime.getRuntime().exec(arrayOf("ls", "-la"))
}

fun safeValidated(req: HttpServletRequest) {
    val count = req.getParameter("count").toInt()
    // ok: vygl.kotlin.kotlin-stdlib.command-injection
    Runtime.getRuntime().exec(arrayOf("repeat", count.toString()))
}
