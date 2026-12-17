package com.example.app

import java.security.SecureRandom
import kotlin.random.Random

class TokenFactory {

    fun generateSessionToken(): String {
        // ruleid: vygl.kotlin.android.insecure-random
        val value = Random.nextLong()
        return value.toString(16)
    }

    fun newOtp(): Int {
        // ruleid: vygl.kotlin.android.insecure-random
        return Random.nextInt(100000, 999999)
    }

    fun generateSecureToken(): ByteArray {
        // ok: vygl.kotlin.android.insecure-random
        val bytes = ByteArray(32)
        SecureRandom().nextBytes(bytes)
        return bytes
    }

    fun pickRandomColorIndex(): Int {
        // ok: vygl.kotlin.android.insecure-random
        return Random.nextInt(0, 5)
    }
}
