package com.example.app

import java.security.MessageDigest

class Hashing {

    fun digests(data: ByteArray) {
        // ruleid: vygl.kotlin.android.weak-message-digest
        val md5 = MessageDigest.getInstance("MD5")
        md5.digest(data)

        // ruleid: vygl.kotlin.android.weak-message-digest
        val sha1 = MessageDigest.getInstance("SHA-1")
        sha1.digest(data)
    }

    fun safe(data: ByteArray) {
        // ok: vygl.kotlin.android.weak-message-digest
        val sha256 = MessageDigest.getInstance("SHA-256")
        sha256.digest(data)
    }
}
