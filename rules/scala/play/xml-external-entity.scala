package controllers

import javax.inject._
import scala.xml.XML
import play.api.mvc._

class FeedController @Inject() (cc: ControllerComponents) extends AbstractController(cc) {

  def importFeed() = Action { request =>
    val body = request.body.asText.getOrElse("")
    // ruleid: vygl.scala.play.xml-external-entity
    val doc = XML.loadString(body)
    Ok((doc \ "title").text)
  }

  def loadByName() = Action { request =>
    val raw = request.getQueryString("xml").getOrElse("")
    // ruleid: vygl.scala.play.xml-external-entity
    val doc = scala.xml.XML.loadString(raw)
    Ok((doc \ "id").text)
  }

  def importSafe() = Action(parse.json) { request =>
    val title = (request.body \ "title").as[String]
    // ok: vygl.scala.play.xml-external-entity
    Ok(title)
  }
}
