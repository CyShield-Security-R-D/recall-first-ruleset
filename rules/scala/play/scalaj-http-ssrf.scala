package controllers

import javax.inject.Inject
import play.api.mvc._
import scalaj.http.Http

class PreviewController @Inject() (cc: ControllerComponents) extends AbstractController(cc) {

  def linkPreview = Action { req =>
    val target = req.getQueryString("link").getOrElse("")
    // ruleid: vygl.scala.play.scalaj-http-ssrf
    val page = Http(target).timeout(2000, 5000).asString
    Ok(page.body.take(512))
  }

  def avatarProxy = Action { implicit req =>
    val origin = req.headers.get("X-Avatar-Origin").getOrElse("")
    // ruleid: vygl.scala.play.scalaj-http-ssrf
    Ok(scalaj.http.Http(origin + "/avatar.png").asBytes.body)
  }

  private def pull(feedAddress: String): String = {
    // ruleid: vygl.scala.play.scalaj-http-ssrf
    Http(feedAddress).header("Accept", "application/rss+xml").asString.body
  }

  def exchangeRates = Action {
    // ok: vygl.scala.play.scalaj-http-ssrf
    Ok(Http("https://rates.internal.example/v1/latest").asString.body)
  }

  def orderStatus = Action { req =>
    val orderNo = req.getQueryString("order").getOrElse("0").toLong
    // ok: vygl.scala.play.scalaj-http-ssrf
    Ok(Http("https://orders.internal.example/v1/status").param("order", orderNo.toString).asString.body)
  }

  def shipment(trackingId: java.util.UUID) = Action {
    // ok: vygl.scala.play.scalaj-http-ssrf
    Ok(Http("https://shipping.internal.example/track").postForm(Seq("id" -> trackingId.toString)).asString.body)
  }
}
