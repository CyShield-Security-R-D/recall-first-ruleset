package gatekeeper

import com.typesafe.config.ConfigFactory
import pdi.jwt.{Jwt, JwtAlgorithm, JwtCirce, JwtClaim}

object BadgeTokens {

  def mint(subject: String): String = {
    val body = JwtClaim(subject = Some(subject)).expiresIn(900)
    // ruleid: vygl.scala.jwt.jwt-hardcoded-key
    Jwt.encode(body, "b4dge-signing-phrase", JwtAlgorithm.HS256)
  }

  private val circeKey = "circe-shared-hmac-2024"

  def inspect(compact: String) = {
    // ruleid: vygl.scala.jwt.jwt-hardcoded-key
    JwtCirce.decodeJson(compact, circeKey, Seq(JwtAlgorithm.HS384))
  }

  def verify(compact: String) = {
    val fallback = "dev-only-" + "fallback"
    // ruleid: vygl.scala.jwt.jwt-hardcoded-key
    Jwt.decode(compact, fallback, Seq(JwtAlgorithm.HS256))
  }

  def mintFromEnv(subject: String): String = {
    val signingKey = sys.env("BADGE_JWT_KEY")
    // ok: vygl.scala.jwt.jwt-hardcoded-key
    Jwt.encode(JwtClaim(subject = Some(subject)), signingKey, JwtAlgorithm.HS256)
  }

  private val settings = ConfigFactory.load()

  def verifyFromConfig(compact: String) = {
    // ok: vygl.scala.jwt.jwt-hardcoded-key
    Jwt.decode(compact, settings.getString("badge.jwt.key"), Seq(JwtAlgorithm.HS256))
  }

  def verifyWith(compact: String, rotatingKey: String) = {
    // ok: vygl.scala.jwt.jwt-hardcoded-key
    JwtCirce.decode(compact, rotatingKey, Seq(JwtAlgorithm.HS512))
  }
}
