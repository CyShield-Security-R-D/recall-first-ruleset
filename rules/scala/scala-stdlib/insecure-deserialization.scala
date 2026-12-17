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

  // load(...) on java.util.Properties or a repository is not YAML deserialization.
  def notYaml(req: HttpServletRequest, users: UserStore): AnyRef = {
    val props = new java.util.Properties()
    // ok: vygl.scala.scala-stdlib.insecure-deserialization
    props.load(req.getReader)
    // ok: vygl.scala.scala-stdlib.insecure-deserialization
    users.load(req.getParameter("id"))
  }

  def inlineYaml(req: HttpServletRequest): AnyRef = {
    // ruleid: vygl.scala.scala-stdlib.insecure-deserialization
    new Yaml().load(req.getParameter("doc"))
  }

  // A SnakeYAML object under an uninformative name is bound by its construction.
  def unnamedYaml(req: HttpServletRequest): AnyRef = {
    val parser = new Yaml()
    // ruleid: vygl.scala.scala-stdlib.insecure-deserialization
    parser.load(req.getParameter("doc"))
  }

  // A SnakeYAML object with no telling name: a typed parameter or a var.
  def unnamedYaml(req: HttpServletRequest, loader: org.yaml.snakeyaml.Yaml, store: java.util.Properties): Any = {
    val body = req.getParameter("b")
    // ruleid: vygl.scala.scala-stdlib.insecure-deserialization
    loader.load(body)
    var p = new org.yaml.snakeyaml.Yaml()
    // ruleid: vygl.scala.scala-stdlib.insecure-deserialization
    p.loadAs(body, classOf[Object])
    // ok: vygl.scala.scala-stdlib.insecure-deserialization
    store.load(new java.io.StringReader(body))
  }
}
