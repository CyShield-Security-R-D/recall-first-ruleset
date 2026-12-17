import java.security.MessageDigest

fun md5Digest(data: ByteArray) {
    // ruleid: vygl.kotlin.kotlin-stdlib.weak-hash
    val md = MessageDigest.getInstance("MD5")
    md.digest(data)
}

fun sha1Digest(data: ByteArray) {
    // ruleid: vygl.kotlin.kotlin-stdlib.weak-hash
    val md = MessageDigest.getInstance("SHA-1")
    md.digest(data)
}

fun sha1NoDash(data: ByteArray) {
    // ruleid: vygl.kotlin.kotlin-stdlib.weak-hash
    val md = MessageDigest.getInstance("SHA1")
    md.digest(data)
}

fun md2WithProvider(data: ByteArray) {
    // ruleid: vygl.kotlin.kotlin-stdlib.weak-hash
    val md = MessageDigest.getInstance("MD2", "SUN")
    md.digest(data)
}

fun sha256Digest(data: ByteArray) {
    // ok: vygl.kotlin.kotlin-stdlib.weak-hash
    val md = MessageDigest.getInstance("SHA-256")
    md.digest(data)
}

fun sha512Digest(data: ByteArray) {
    // ok: vygl.kotlin.kotlin-stdlib.weak-hash
    val md = MessageDigest.getInstance("SHA-512")
    md.digest(data)
}
