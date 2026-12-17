package config

import play.api.Configuration

object AppConfig {

  def insecure(): Configuration =
    Configuration.from(
      Map(
        // ruleid: vygl.scala.play.hardcoded-application-secret
        "play.http.secret.key" -> "changeme-super-secret-key-12345",
        "play.i18n.langs" -> "en"
      )
    )

  def insecureLegacy(): Configuration =
    Configuration.from(
      Map(
        // ruleid: vygl.scala.play.hardcoded-application-secret
        "play.crypto.secret" -> "abcdef0123456789deadbeef",
        "play.i18n.langs" -> "en"
      )
    )

  def secure(): Configuration =
    Configuration.from(
      Map(
        // ok: vygl.scala.play.hardcoded-application-secret
        "play.http.secret.key" -> sys.env("APPLICATION_SECRET"),
        "play.i18n.langs" -> "en"
      )
    )
}
