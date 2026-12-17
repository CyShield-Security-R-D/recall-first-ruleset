package com.example.app

import javax.net.ssl.HostnameVerifier
import javax.net.ssl.HttpsURLConnection
import javax.net.ssl.SSLSession

class HostVerify {

    fun installLambda() {
        // ruleid: vygl.kotlin.android.permissive-hostname-verifier
        val verifier = HostnameVerifier { hostname, session -> true }
        HttpsURLConnection.setDefaultHostnameVerifier(verifier)
    }

    fun installAnon(): HostnameVerifier {
        return object : HostnameVerifier {
            // ruleid: vygl.kotlin.android.permissive-hostname-verifier
            override fun verify(hostname: String, session: SSLSession): Boolean {
                return true
            }
        }
    }

    fun safe(): HostnameVerifier {
        return object : HostnameVerifier {
            // ok: vygl.kotlin.android.permissive-hostname-verifier
            override fun verify(hostname: String, session: SSLSession): Boolean {
                return hostname == "api.example.com"
            }
        }
    }
}
