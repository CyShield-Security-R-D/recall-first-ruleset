package com.example.io

import java.io.{ObjectInputStream, ByteArrayInputStream}
import java.beans.XMLDecoder
import org.yaml.snakeyaml.Yaml
import javax.servlet.http.HttpServletRequest

object SessionDecoder {

  def decode(req: HttpServletRequest): ObjectInputStream = {
    val in = req.getInputStream
    // ruleid: vygl.scala.scala-stdlib.insecure-deserialization
    new ObjectInputStream(in)
  }

  def decodeFq(req: HttpServletRequest): java.io.ObjectInputStream = {
    val in = req.getInputStream
    // ruleid: vygl.scala.scala-stdlib.insecure-deserialization
    new java.io.ObjectInputStream(in)
  }

  def decodeFromParam(req: HttpServletRequest): ObjectInputStream = {
    val raw = req.getParameter("state")
    val bytes = java.util.Base64.getDecoder.decode(raw)
    // ruleid: vygl.scala.scala-stdlib.insecure-deserialization
    new ObjectInputStream(new ByteArrayInputStream(bytes))
  }

  def decodeXml(req: HttpServletRequest): XMLDecoder = {
    val in = req.getInputStream
    // ruleid: vygl.scala.scala-stdlib.insecure-deserialization
    new XMLDecoder(in)
  }

  def decodeYaml(req: HttpServletRequest): AnyRef = {
    val raw = req.getParameter("doc")
    val yaml = new Yaml()
    // ruleid: vygl.scala.scala-stdlib.insecure-deserialization
    yaml.load(raw)
  }

  def decodeTrustedFile(): ObjectInputStream = {
    val in = getClass.getResourceAsStream("/config.ser")
    // ok: vygl.scala.scala-stdlib.insecure-deserialization
    new ObjectInputStream(in)
  }
}
