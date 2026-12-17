package com.example.app

import javax.crypto.Cipher

class CryptoUtil {

    fun encryptors() {
        // ruleid: vygl.kotlin.android.weak-cipher
        val des = Cipher.getInstance("DES/CBC/PKCS5Padding")

        // ruleid: vygl.kotlin.android.weak-cipher
        val ecb = Cipher.getInstance("AES/ECB/PKCS5Padding")

        // ruleid: vygl.kotlin.android.weak-cipher
        val rc4 = Cipher.getInstance("RC4")
    }

    fun safe() {
        // ok: vygl.kotlin.android.weak-cipher
        val gcm = Cipher.getInstance("AES/GCM/NoPadding")
    }
}
