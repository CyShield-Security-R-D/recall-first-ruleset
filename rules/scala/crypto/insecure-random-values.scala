package accounts

import java.security.SecureRandom
import java.util.Base64
import scala.util.Random

object ResetLinks {

  def resetCode(): String = {
    // ruleid: vygl.scala.crypto.insecure-random-values
    Random.alphanumeric.take(24).mkString
  }

  def pairingPin(): Int = {
    // ruleid: vygl.scala.crypto.insecure-random-values
    100000 + Random.nextInt(900000)
  }

  def saltFor(user: String): Array[Byte] = {
    val salt = new Array[Byte](16)
    // ruleid: vygl.scala.crypto.insecure-random-values
    scala.util.Random.nextBytes(salt)
    salt
  }

  def correlationSeed(): Long = {
    // ruleid: vygl.scala.crypto.insecure-random-values
    scala.util.Random.nextLong()
  }

  private val strong = new SecureRandom()

  def strongResetCode(): String = {
    val raw = new Array[Byte](18)
    // ok: vygl.scala.crypto.insecure-random-values
    strong.nextBytes(raw)
    Base64.getUrlEncoder.withoutPadding.encodeToString(raw)
  }

  def strongPin(): Int = {
    // ok: vygl.scala.crypto.insecure-random-values
    100000 + strong.nextInt(900000)
  }

  def shuffledMenu(items: List[String]): List[String] = {
    // ok: vygl.scala.crypto.insecure-random-values
    Random.shuffle(items)
  }
}
