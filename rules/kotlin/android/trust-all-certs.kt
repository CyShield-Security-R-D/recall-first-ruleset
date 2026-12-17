package com.example.app

import java.security.cert.X509Certificate
import javax.net.ssl.X509TrustManager

class InsecureTrust {

    fun build(): X509TrustManager {
        return object : X509TrustManager {
            // ruleid: vygl.kotlin.android.trust-all-certs
            override fun checkServerTrusted(chain: Array<X509Certificate>, authType: String) {
            }

            override fun checkClientTrusted(chain: Array<X509Certificate>, authType: String) {
                chain[0].checkValidity()
            }

            override fun getAcceptedIssuers(): Array<X509Certificate> = arrayOf()
        }
    }

    fun safe(): X509TrustManager {
        return object : X509TrustManager {
            // ok: vygl.kotlin.android.trust-all-certs
            override fun checkServerTrusted(chain: Array<X509Certificate>, authType: String) {
                if (chain.isEmpty()) throw IllegalArgumentException("empty chain")
                chain[0].checkValidity()
            }

            override fun checkClientTrusted(chain: Array<X509Certificate>, authType: String) {
                chain[0].checkValidity()
            }

            override fun getAcceptedIssuers(): Array<X509Certificate> = arrayOf()
        }
    }
}
