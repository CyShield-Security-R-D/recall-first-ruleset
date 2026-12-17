package controllers

import javax.inject._
import play.api.mvc._
import play.api.http.ContentTypes

class HtmlController @Inject() (cc: ControllerComponents) extends AbstractController(cc) {

  def search() = Action { request =>
    val q = request.getQueryString("q").getOrElse("")
    // ruleid: vygl.scala.play.controller-html-content-type-xss
    Ok("<h1>Results for " + q + "</h1>").as("text/html")
  }

  def banner() = Action { request =>
    val msg = request.body.asText.getOrElse("")
    // ruleid: vygl.scala.play.controller-html-content-type-xss
    Ok("<div>" + msg + "</div>").as("text/html; charset=utf-8")
  }

  def upper() = Action { request =>
    val q = request.headers.get("X-Q").getOrElse("")
    // ruleid: vygl.scala.play.controller-html-content-type-xss
    Ok("<p>" + q + "</p>").as("TEXT/HTML")
  }

  def constType() = Action { request =>
    val q = request.session("u")
    // ruleid: vygl.scala.play.controller-html-content-type-xss
    Ok("<p>" + q + "</p>").as(ContentTypes.HTML)
  }

  def htmlConst() = Action { request =>
    val q = request.flash("m").getOrElse("")
    // ruleid: vygl.scala.play.controller-html-content-type-xss
    Ok("<p>" + q + "</p>").as(HTML)
  }

  def viaHeader() = Action { request =>
    val q = request.getQueryString("q").getOrElse("")
    // ruleid: vygl.scala.play.controller-html-content-type-xss
    Ok("<p>" + q + "</p>").withHeaders(("Content-Type", "text/html"))
  }

  def safeEscaped() = Action { request =>
    val q = request.getQueryString("q").getOrElse("")
    val safe = org.apache.commons.text.StringEscapeUtils.escapeHtml4(q)
    // ok: vygl.scala.play.controller-html-content-type-xss
    Ok("<h1>Results for " + safe + "</h1>").as("text/html")
  }

  def safeJson() = Action { request =>
    val q = request.getQueryString("q").getOrElse("")
    // ok: vygl.scala.play.controller-html-content-type-xss
    Ok("{\"q\":\"" + q + "\"}").as("application/json")
  }
}
