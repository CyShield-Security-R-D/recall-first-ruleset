package com.example.app

import javax.crypto.spec.IvParameterSpec
import javax.crypto.spec.SecretKeySpec

class CryptoConfig {

    fun staticKey(): SecretKeySpec {
        // ruleid: vygl.kotlin.android.hardcoded-crypto-key-iv
        return SecretKeySpec("0123456789abcdef".toByteArray(), "AES")
    }

    fun staticIvString(): IvParameterSpec {
        // ruleid: vygl.kotlin.android.hardcoded-crypto-key-iv
        return IvParameterSpec("1234567890123456".toByteArray())
    }

    fun zeroIv(): IvParameterSpec {
        // ruleid: vygl.kotlin.android.hardcoded-crypto-key-iv
        return IvParameterSpec(byteArrayOf(0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0))
    }

    fun derivedKey(keyBytes: ByteArray): SecretKeySpec {
        // ok: vygl.kotlin.android.hardcoded-crypto-key-iv
        return SecretKeySpec(keyBytes, "AES")
    }

    fun randomIv(ivBytes: ByteArray): IvParameterSpec {
        // ok: vygl.kotlin.android.hardcoded-crypto-key-iv
        return IvParameterSpec(ivBytes)
    }
}
