import java.security.cert.X509Certificate
import javax.net.ssl.HostnameVerifier
import javax.net.ssl.SSLContext
import javax.net.ssl.X509TrustManager

fun trustAllManager(): X509TrustManager {
    // ruleid: vygl.kotlin.kotlin-stdlib.trust-all-certs
    return object : X509TrustManager {
        override fun checkClientTrusted(chain: Array<X509Certificate>, authType: String) {}
        override fun checkServerTrusted(chain: Array<X509Certificate>, authType: String) {
        }
        override fun getAcceptedIssuers(): Array<X509Certificate>? = arrayOf()
    }
}

fun nullIssuersManager(): X509TrustManager {
    // ruleid: vygl.kotlin.kotlin-stdlib.trust-all-certs
    return object : X509TrustManager {
        override fun checkClientTrusted(chain: Array<X509Certificate>, authType: String) {}
        override fun checkServerTrusted(chain: Array<X509Certificate>, authType: String) {}
        override fun getAcceptedIssuers(): Array<X509Certificate>? {
            return null
        }
    }
}

fun allowAllHostnames() {
    // ruleid: vygl.kotlin.kotlin-stdlib.trust-all-certs
    val verifier = HostnameVerifier { hostname, session -> true }
}

fun safeDefaultContext(): SSLContext {
    // ok: vygl.kotlin.kotlin-stdlib.trust-all-certs
    return SSLContext.getInstance("TLSv1.3")
}
