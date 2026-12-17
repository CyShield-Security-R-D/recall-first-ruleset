package com.example.tls

import java.security.cert.X509Certificate
import javax.net.ssl.{X509TrustManager, HostnameVerifier, SSLSession}

class TrustEverything extends X509TrustManager {
  def checkClientTrusted(chain: Array[X509Certificate], authType: String): Unit = {}
  // ruleid: vygl.scala.scala-stdlib.trust-all-certs
  def checkServerTrusted(chain: Array[X509Certificate], authType: String): Unit = {}
  def getAcceptedIssuers: Array[X509Certificate] = Array.empty
}

class AllowAllHosts extends HostnameVerifier {
  // ruleid: vygl.scala.scala-stdlib.trust-all-certs
  override def verify(hostname: String, session: SSLSession): Boolean = { true }
}

class StrictHosts extends HostnameVerifier {
  // ok: vygl.scala.scala-stdlib.trust-all-certs
  override def verify(hostname: String, session: SSLSession): Boolean = {
    hostname == "api.example.com"
  }
}
