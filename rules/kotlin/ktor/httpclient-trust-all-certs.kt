import javax.net.ssl.HostnameVerifier
import javax.net.ssl.X509TrustManager
import java.security.cert.X509Certificate

// ruleid: vygl.kotlin.ktor.httpclient-trust-all-certs
val trustAll = object : X509TrustManager {
    override fun checkClientTrusted(chain: Array<X509Certificate>, authType: String) {}
    override fun checkServerTrusted(chain: Array<X509Certificate>, authType: String) {}
    override fun getAcceptedIssuers(): Array<X509Certificate> = arrayOf()
}

// ruleid: vygl.kotlin.ktor.httpclient-trust-all-certs
val noVerify = HostnameVerifier { _, _ -> true }

// ok: vygl.kotlin.ktor.httpclient-trust-all-certs
val strictVerify = HostnameVerifier { host, session -> host == session.peerHost }
