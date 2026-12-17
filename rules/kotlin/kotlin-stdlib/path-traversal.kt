import java.io.File
import java.io.FileInputStream
import java.io.FileOutputStream
import java.io.FileReader
import java.io.FileWriter
import java.io.RandomAccessFile
import java.io.PrintWriter
import java.nio.file.Paths
import java.nio.file.Path
import java.nio.file.Files
import javax.servlet.http.HttpServletRequest

fun readText(req: HttpServletRequest) {
    val name = req.getParameter("file")
    // ruleid: vygl.kotlin.kotlin-stdlib.path-traversal
    val content = File("/var/data/" + name).readText()
}

// Same accessor name on a receiver that is not a servlet request: not request data.
fun readTextOtherReceiverType(req: LocalSettings) {
    val name = req.getParameter("file")
    // ok: vygl.kotlin.kotlin-stdlib.path-traversal
    val content = File("/var/data/" + name).readText()
}

fun openStream(req: HttpServletRequest) {
    val path = req.getHeader("X-Path")
    // ruleid: vygl.kotlin.kotlin-stdlib.path-traversal
    val stream = FileInputStream(path)
}

fun writeOut(req: HttpServletRequest) {
    val name = req.getParameter("doc")
    // ruleid: vygl.kotlin.kotlin-stdlib.path-traversal
    val out = FileOutputStream("/var/data/" + name)
}

fun fileReaderSink(req: HttpServletRequest) {
    val name = req.getParameter("f")
    // ruleid: vygl.kotlin.kotlin-stdlib.path-traversal
    val r = FileReader(name)
}

fun fileWriterSink(req: HttpServletRequest) {
    val name = req.getParameter("f")
    // ruleid: vygl.kotlin.kotlin-stdlib.path-traversal
    val w = FileWriter(name)
}

fun randomAccess(req: HttpServletRequest) {
    val name = req.getQueryString()
    // ruleid: vygl.kotlin.kotlin-stdlib.path-traversal
    val raf = RandomAccessFile(name, "r")
}

fun printWriterSink(req: HttpServletRequest) {
    val name = req.getParameter("log")
    // ruleid: vygl.kotlin.kotlin-stdlib.path-traversal
    val pw = PrintWriter(name)
}

fun pathsGet(req: HttpServletRequest) {
    val p = req.getPathInfo()
    // ruleid: vygl.kotlin.kotlin-stdlib.path-traversal
    val path = Paths.get(p)
}

fun pathOf(req: HttpServletRequest) {
    val p = req.getServletPath()
    // ruleid: vygl.kotlin.kotlin-stdlib.path-traversal
    val path = Path.of(p)
}

fun nioReadAllBytes(req: HttpServletRequest) {
    val name = req.getParameter("file")
    // ruleid: vygl.kotlin.kotlin-stdlib.path-traversal
    val bytes = Files.readAllBytes(Paths.get(name))
}

fun nioNewInputStream(req: HttpServletRequest) {
    val name = req.getParameter("file")
    // ruleid: vygl.kotlin.kotlin-stdlib.path-traversal
    val s = Files.newInputStream(Paths.get(name))
}

fun nioWrite(req: HttpServletRequest) {
    val name = req.getParameter("file")
    // ruleid: vygl.kotlin.kotlin-stdlib.path-traversal
    Files.write(Paths.get(name), byteArrayOf())
}

fun nioCopy(req: HttpServletRequest) {
    val name = req.getParameter("file")
    // ruleid: vygl.kotlin.kotlin-stdlib.path-traversal
    Files.copy(Paths.get(name), Paths.get("/tmp/x"))
}

fun nioDelete(req: HttpServletRequest) {
    val name = req.getParameter("file")
    // ruleid: vygl.kotlin.kotlin-stdlib.path-traversal
    Files.delete(Paths.get(name))
}

fun readBytesExt(req: HttpServletRequest) {
    val name = req.getParameter("doc")
    // ruleid: vygl.kotlin.kotlin-stdlib.path-traversal
    File(name).readBytes()
}

fun writeTextExt(req: HttpServletRequest) {
    val name = req.getParameter("doc")
    // ruleid: vygl.kotlin.kotlin-stdlib.path-traversal
    File(name).writeText("data")
}

fun appendTextExt(req: HttpServletRequest) {
    val name = req.getParameter("doc")
    // ruleid: vygl.kotlin.kotlin-stdlib.path-traversal
    File(name).appendText("more")
}

fun forEachLineExt(req: HttpServletRequest) {
    val name = req.getParameter("doc")
    // ruleid: vygl.kotlin.kotlin-stdlib.path-traversal
    File(name).forEachLine { println(it) }
}

fun bufferedReaderExt(req: HttpServletRequest) {
    val name = req.getParameter("doc")
    // ruleid: vygl.kotlin.kotlin-stdlib.path-traversal
    File(name).bufferedReader().use { it.readLine() }
}

fun inputStreamExt(req: HttpServletRequest) {
    val name = req.getParameter("doc")
    // ruleid: vygl.kotlin.kotlin-stdlib.path-traversal
    File(name).inputStream()
}

fun copyToExt(req: HttpServletRequest) {
    val name = req.getParameter("doc")
    // ruleid: vygl.kotlin.kotlin-stdlib.path-traversal
    File(name).copyTo(File("/tmp/x"))
}

fun resolveExt(req: HttpServletRequest) {
    val name = req.getParameter("doc")
    val base = File("/var/data")
    // ruleid: vygl.kotlin.kotlin-stdlib.path-traversal
    base.resolve(name).readText()
}

fun springResourceUtils(req: HttpServletRequest) {
    val name = req.getParameter("f")
    // ruleid: vygl.kotlin.kotlin-stdlib.path-traversal
    val f = ResourceUtils.getFile("file:/var/data/" + name)
}

fun springFileSystemResource(req: HttpServletRequest) {
    val name = req.getParameter("f")
    // ruleid: vygl.kotlin.kotlin-stdlib.path-traversal
    val res = FileSystemResource(name)
}

fun safeAllowlist(req: HttpServletRequest) {
    val name = req.getParameter("file")
    val allowed = listOf("report.pdf", "summary.pdf")
    val safe = if (allowed.contains(name)) name else "default.pdf"
    val safePath = isSafePath(safe)
    // ok: vygl.kotlin.kotlin-stdlib.path-traversal
    File("/var/data/" + safePath).readText()
}

fun safeCanonical(req: HttpServletRequest) {
    val name = req.getParameter("file")
    val base = File("/var/data")
    val resolved = File(base, name).canonicalPath
    // ok: vygl.kotlin.kotlin-stdlib.path-traversal
    File(resolved).readText()
}

fun safeStaticPath() {
    // ok: vygl.kotlin.kotlin-stdlib.path-traversal
    File("/var/data/index.html").readText()
}
