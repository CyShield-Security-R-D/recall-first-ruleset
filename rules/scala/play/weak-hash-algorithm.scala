package services

import java.security.MessageDigest
import javax.crypto.Cipher

class TokenService {

  def fingerprint(data: Array[Byte]): Array[Byte] = {
    // ruleid: vygl.scala.play.weak-hash-algorithm
    val md = MessageDigest.getInstance("MD5")
    md.digest(data)
  }

  def legacyDigest(data: Array[Byte]): Array[Byte] = {
    // ruleid: vygl.scala.play.weak-hash-algorithm
    val md = MessageDigest.getInstance("SHA-1")
    md.digest(data)
  }

  def legacyCipher(): Cipher = {
    // ruleid: vygl.scala.play.weak-hash-algorithm
    Cipher.getInstance("DES/CBC/PKCS5Padding")
  }

  def strongFingerprint(data: Array[Byte]): Array[Byte] = {
    // ok: vygl.scala.play.weak-hash-algorithm
    val md = MessageDigest.getInstance("SHA-256")
    md.digest(data)
  }

  def strongCipher(): Cipher = {
    // ok: vygl.scala.play.weak-hash-algorithm
    Cipher.getInstance("AES/GCM/NoPadding")
  }
}
