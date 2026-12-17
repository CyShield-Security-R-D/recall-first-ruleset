package gatekeeper

import com.auth0.jwt.JWT
import com.auth0.jwt.algorithms.Algorithm

class KioskTokens(vault: SecretVault) {

  def issue(kioskId: String): String = {
    // ruleid: vygl.scala.jwt.jwt-hmac-hardcoded-secret
    val alg = Algorithm.HMAC256("kiosk-fleet-hmac-phrase")
    JWT.create().withSubject(kioskId).sign(alg)
  }

  def check(compact: String): Boolean = {
    // ruleid: vygl.scala.jwt.jwt-hmac-hardcoded-secret
    val checker = JWT.require(Algorithm.HMAC512("an0ther-embedded-value")).build()
    scala.util.Try(checker.verify(compact)).isSuccess
  }

  // ruleid: vygl.scala.jwt.jwt-hmac-hardcoded-secret
  private val legacyAlg = Algorithm.HMAC384("legacy384")

  def issueFromEnv(kioskId: String): String = {
    // ok: vygl.scala.jwt.jwt-hmac-hardcoded-secret
    val alg = Algorithm.HMAC256(sys.env("KIOSK_JWT_SECRET"))
    JWT.create().withSubject(kioskId).sign(alg)
  }

  def checkWithVault(compact: String): Boolean = {
    val material: Array[Byte] = vault.fetch("kiosk/jwt")
    // ok: vygl.scala.jwt.jwt-hmac-hardcoded-secret
    val checker = JWT.require(Algorithm.HMAC512(material)).build()
    scala.util.Try(checker.verify(compact)).isSuccess
  }

  def issueAsymmetric(kioskId: String, keys: RsaPair): String = {
    // ok: vygl.scala.jwt.jwt-hmac-hardcoded-secret
    JWT.create().withSubject(kioskId).sign(Algorithm.RSA256(keys.public, keys.secret))
  }
}
