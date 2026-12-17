import java.io.ByteArrayInputStream
import java.io.ObjectInputStream
import javax.servlet.http.HttpServletRequest

fun deserRequest(req: HttpServletRequest) {
    val input = req.getInputStream()
    val ois = ObjectInputStream(input)
    // ruleid: vygl.kotlin.kotlin-stdlib.insecure-deserialization
    val obj = ois.readObject()
}

fun deserBytes(req: HttpServletRequest) {
    val raw = req.getParameter("payload").toByteArray()
    val ois = ObjectInputStream(ByteArrayInputStream(raw))
    // ruleid: vygl.kotlin.kotlin-stdlib.insecure-deserialization
    ois.readUnshared()
}

fun deserStreamCtor(req: HttpServletRequest) {
    val input = req.inputStream
    val ois = ObjectInputStream(input)
    // ruleid: vygl.kotlin.kotlin-stdlib.insecure-deserialization
    ois.readObject()
}

fun safeTrustedFile() {
    val ois = ObjectInputStream(javaClass.getResourceAsStream("/cache.ser"))
    // ok: vygl.kotlin.kotlin-stdlib.insecure-deserialization
    ois.readObject()
}
