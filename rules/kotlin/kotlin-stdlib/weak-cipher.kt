import javax.crypto.Cipher

fun desCipher() {
    // ruleid: vygl.kotlin.kotlin-stdlib.weak-cipher
    val c = Cipher.getInstance("DES/CBC/PKCS5Padding")
}

fun rc4Cipher() {
    // ruleid: vygl.kotlin.kotlin-stdlib.weak-cipher
    val c = Cipher.getInstance("RC4")
}

fun ecbCipher() {
    // ruleid: vygl.kotlin.kotlin-stdlib.weak-cipher
    val c = Cipher.getInstance("AES/ECB/PKCS5Padding")
}

fun bareAes() {
    // ruleid: vygl.kotlin.kotlin-stdlib.weak-cipher
    val c = Cipher.getInstance("AES")
}

fun tripleDes() {
    // ruleid: vygl.kotlin.kotlin-stdlib.weak-cipher
    val c = Cipher.getInstance("DESede/CBC/NoPadding")
}

fun safeGcm() {
    // ok: vygl.kotlin.kotlin-stdlib.weak-cipher
    val c = Cipher.getInstance("AES/GCM/NoPadding")
}

fun safeCbc() {
    // ok: vygl.kotlin.kotlin-stdlib.weak-cipher
    val c = Cipher.getInstance("AES/CBC/PKCS5Padding")
}
