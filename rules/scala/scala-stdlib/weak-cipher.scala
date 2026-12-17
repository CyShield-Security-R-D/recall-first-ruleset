package com.example.crypto

import javax.crypto.Cipher
import javax.crypto.KeyGenerator

object CipherFactory {

  def desCipher(): Cipher = {
    // ruleid: vygl.scala.scala-stdlib.weak-cipher
    Cipher.getInstance("DES/CBC/PKCS5Padding")
  }

  def tripleDesCipher(): Cipher = {
    // ruleid: vygl.scala.scala-stdlib.weak-cipher
    javax.crypto.Cipher.getInstance("DESede/ECB/PKCS5Padding")
  }

  def ecbCipher(): Cipher = {
    // ruleid: vygl.scala.scala-stdlib.weak-cipher
    Cipher.getInstance("AES/ECB/PKCS5Padding")
  }

  def rc4Cipher(): Cipher = {
    // ruleid: vygl.scala.scala-stdlib.weak-cipher
    Cipher.getInstance("RC4")
  }

  def desKey(): Unit = {
    // ruleid: vygl.scala.scala-stdlib.weak-cipher
    val kg = KeyGenerator.getInstance("DES")
    kg.generateKey()
  }

  def aesGcm(): Cipher = {
    // ok: vygl.scala.scala-stdlib.weak-cipher
    Cipher.getInstance("AES/GCM/NoPadding")
  }
}
