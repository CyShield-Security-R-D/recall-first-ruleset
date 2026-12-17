package com.example.crypto

import java.security.MessageDigest

object Hashing {

  def md5(data: Array[Byte]): Array[Byte] = {
    // ruleid: vygl.scala.scala-stdlib.weak-hash
    val md = MessageDigest.getInstance("MD5")
    md.digest(data)
  }

  def sha1(data: Array[Byte]): Array[Byte] = {
    // ruleid: vygl.scala.scala-stdlib.weak-hash
    val md = java.security.MessageDigest.getInstance("SHA-1")
    md.digest(data)
  }

  def md2(data: Array[Byte]): Array[Byte] = {
    // ruleid: vygl.scala.scala-stdlib.weak-hash
    MessageDigest.getInstance("MD2").digest(data)
  }

  def sha256(data: Array[Byte]): Array[Byte] = {
    // ok: vygl.scala.scala-stdlib.weak-hash
    val md = MessageDigest.getInstance("SHA-256")
    md.digest(data)
  }
}
