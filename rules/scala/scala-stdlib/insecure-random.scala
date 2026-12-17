package com.example.tokens

import scala.util.Random
import java.security.SecureRandom

object TokenFactory {

  def sessionId(): String = {
    // ruleid: vygl.scala.scala-stdlib.insecure-random
    val rng = new scala.util.Random()
    rng.alphanumeric.take(32).mkString
  }

  def resetCode(): String = {
    // ruleid: vygl.scala.scala-stdlib.insecure-random
    scala.util.Random.alphanumeric.take(8).mkString
  }

  def nonce(): Int = {
    // ruleid: vygl.scala.scala-stdlib.insecure-random
    scala.util.Random.nextInt(1000000)
  }

  def javaRandomToken(): Long = {
    // ruleid: vygl.scala.scala-stdlib.insecure-random
    val r = new java.util.Random()
    r.nextLong()
  }

  def secureToken(): String = {
    // ok: vygl.scala.scala-stdlib.insecure-random
    val sr = new SecureRandom()
    val bytes = new Array[Byte](32)
    sr.nextBytes(bytes)
    java.util.Base64.getUrlEncoder.encodeToString(bytes)
  }
}
