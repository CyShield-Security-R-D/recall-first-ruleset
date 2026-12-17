import java.security.MessageDigest
import javax.crypto.Cipher

fun hashPassword(pw: String): ByteArray {
    // ruleid: vygl.kotlin.ktor.weak-crypto-algorithm
    val md = MessageDigest.getInstance("MD5")
    return md.digest(pw.toByteArray())
}

fun legacyHash(data: ByteArray): ByteArray {
    // ruleid: vygl.kotlin.ktor.weak-crypto-algorithm
    return MessageDigest.getInstance("SHA-1").digest(data)
}

fun encryptLegacy(): Cipher {
    // ruleid: vygl.kotlin.ktor.weak-crypto-algorithm
    return Cipher.getInstance("AES/ECB/PKCS5Padding")
}

fun encryptDes(): Cipher {
    // ruleid: vygl.kotlin.ktor.weak-crypto-algorithm
    return Cipher.getInstance("DES/CBC/PKCS5Padding")
}

fun strongHash(data: ByteArray): ByteArray {
    // ok: vygl.kotlin.ktor.weak-crypto-algorithm
    return MessageDigest.getInstance("SHA-256").digest(data)
}

fun encryptStrong(): Cipher {
    // ok: vygl.kotlin.ktor.weak-crypto-algorithm
    return Cipher.getInstance("AES/GCM/NoPadding")
}
