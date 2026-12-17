import kotlin.random.Random

fun generateToken(): String {
    val sb = StringBuilder()
    repeat(32) {
        // ruleid: vygl.kotlin.kotlin-stdlib.insecure-random
        sb.append(Random.nextInt(0, 16).toString(16))
    }
    return sb.toString()
}

fun generateSessionKey(): ByteArray {
    val key = ByteArray(16)
    // ruleid: vygl.kotlin.kotlin-stdlib.insecure-random
    Random.nextBytes(key)
    return key
}

fun newPasswordResetCode(): Long {
    // ruleid: vygl.kotlin.kotlin-stdlib.insecure-random
    return java.util.Random().nextLong()
}

fun pickRandomBanner(): Int {
    // ok: vygl.kotlin.kotlin-stdlib.insecure-random
    return Random.nextInt(0, 5)
}

fun generateSecureToken(): ByteArray {
    val key = ByteArray(32)
    // ok: vygl.kotlin.kotlin-stdlib.insecure-random
    java.security.SecureRandom().nextBytes(key)
    return key
}
