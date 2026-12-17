package com.example.app

import javax.crypto.spec.SecretKeySpec

class Secrets {

    fun setup() {
        // ruleid: vygl.kotlin.android.hardcoded-secret
        val apiKey = "sk_live_9f8a7b6c5d4e3f2a1b0c"

        // ruleid: vygl.kotlin.android.hardcoded-secret
        val dbPassword = "Sup3rSecretP@ss"

        // ruleid: vygl.kotlin.android.hardcoded-secret
        val key = SecretKeySpec("0123456789abcdef".toByteArray(), "AES")
    }

    fun safe(injectedKey: ByteArray) {
        // ok: vygl.kotlin.android.hardcoded-secret
        val key = SecretKeySpec(injectedKey, "AES")
        // ok: vygl.kotlin.android.hardcoded-secret
        val endpoint = "https://api.example.com"
    }
}
