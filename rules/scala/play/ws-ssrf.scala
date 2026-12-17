package controllers

import javax.inject._
import scala.concurrent.ExecutionContext
import play.api.mvc._
import play.api.libs.ws._

class ProxyController @Inject() (cc: ControllerComponents, ws: WSClient, wsClient: WSClient)(implicit
    ec: ExecutionContext
) extends AbstractController(cc) {

  def fetch() = Action.async { request =>
    val target = request.getQueryString("url").getOrElse("")
    // ruleid: vygl.scala.play.ws-ssrf
    ws.url(target).get().map(r => Ok(r.body))
  }

  def callback() = Action.async { request =>
    val hook = request.headers.get("X-Callback").getOrElse("")
    // ruleid: vygl.scala.play.ws-ssrf
    ws.url(hook).post("ping").map(r => Ok(r.body))
  }

  def fromBody() = Action.async { request =>
    val target = request.body.asFormUrlEncoded.get("url").head
    // ruleid: vygl.scala.play.ws-ssrf
    wsClient.url(target).get().map(r => Ok(r.body))
  }

  def fromCookie() = Action.async { request =>
    val target = request.cookies.get("next").map(_.value).getOrElse("")
    // ruleid: vygl.scala.play.ws-ssrf
    ws.url(target).get().map(r => Ok(r.body))
  }

  def fetchSafe() = Action.async { request =>
    val name = request.getQueryString("feed").getOrElse("news")
    val url = if (name == "blog") "https://api.internal/blog" else "https://api.internal/news"
    // ok: vygl.scala.play.ws-ssrf
    ws.url(url).get().map(r => Ok(r.body))
  }
}
