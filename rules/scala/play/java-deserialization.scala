package controllers

import javax.inject._
import java.io._
import java.beans.XMLDecoder
import play.api.mvc._

class ImportController @Inject() (cc: ControllerComponents) extends AbstractController(cc) {

  def restore() = Action { request =>
    val bytes = request.body.asRaw.get.asBytes().get.toArray
    val bis = new ByteArrayInputStream(bytes)
    // ruleid: vygl.scala.play.java-deserialization
    val obj = new ObjectInputStream(bis).readObject()
    Ok(obj.toString)
  }

  def restoreDirect() = Action { request =>
    val bytes = request.body.asBytes().get.toArray
    // ruleid: vygl.scala.play.java-deserialization
    val ois = new ObjectInputStream(new ByteArrayInputStream(bytes))
    Ok(ois.readObject().toString)
  }

  def restoreFq() = Action { request =>
    val bytes = request.body.asBytes().get.toArray
    val bis = new ByteArrayInputStream(bytes)
    // ruleid: vygl.scala.play.java-deserialization
    val obj = new java.io.ObjectInputStream(bis).readObject()
    Ok(obj.toString)
  }

  def restoreXml() = Action { request =>
    val bytes = request.body.asBytes().get.toArray
    val bis = new ByteArrayInputStream(bytes)
    // ruleid: vygl.scala.play.java-deserialization
    val dec = new XMLDecoder(bis)
    Ok(dec.readObject().toString)
  }

  def restoreSafe() = Action(parse.json) { request =>
    val name = (request.body \ "name").as[String]
    // ok: vygl.scala.play.java-deserialization
    Ok("loaded " + name)
  }
}
