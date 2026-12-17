package services

import play.api.libs.ws.ssl._

object WsTls {

  def insecureConfig(): SSLConfigSettings = {
    val base = SSLConfigSettings()
    // ruleid: vygl.scala.play.ws-ssl-verification-disabled
    base.copy(loose = base.loose.copy(acceptAnyCertificate = true))
  }

  def insecureLoose(): SSLLooseConfig = {
    // ruleid: vygl.scala.play.ws-ssl-verification-disabled
    SSLLooseConfig(acceptAnyCertificate = true)
  }

  def secureConfig(): SSLConfigSettings = {
    val base = SSLConfigSettings()
    // ok: vygl.scala.play.ws-ssl-verification-disabled
    base.copy(loose = base.loose.copy(acceptAnyCertificate = false))
  }
}
