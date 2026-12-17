package controllers

import javax.inject._
import play.api.mvc._
import play.twirl.api.Html
import play.twirl.api.HtmlFormat
import play.twirl.api.JavaScript
import play.twirl.api.Txt
import play.twirl.api.Xml

class PageController @Inject() (cc: ControllerComponents) extends AbstractController(cc) {

  def greet() = Action { request =>
    val name = request.getQueryString("name").getOrElse("")
    // ruleid: vygl.scala.play.twirl-html-xss
    Ok(Html("<h1>Hello " + name + "</h1>"))
  }

  def banner() = Action { request =>
    val msg = request.getQueryString("msg").getOrElse("")
    // ruleid: vygl.scala.play.twirl-html-xss
    Ok(HtmlFormat.raw(msg))
  }

  def fill() = Action { request =>
    val msg = request.body.asText.getOrElse("")
    // ruleid: vygl.scala.play.twirl-html-xss
    Ok(HtmlFormat.fill(scala.collection.immutable.Seq(Html(msg))))
  }

  def scriptVar() = Action { request =>
    val v = request.headers.get("X-Val").getOrElse("")
    // ruleid: vygl.scala.play.twirl-html-xss
    Ok(JavaScript("var x = '" + v + "';"))
  }

  def txt() = Action { request =>
    val v = request.session("u")
    // ruleid: vygl.scala.play.twirl-html-xss
    Ok(Txt(v))
  }

  def xml() = Action { request =>
    val v = request.cookies.get("c").map(_.value).getOrElse("")
    // ruleid: vygl.scala.play.twirl-html-xss
    Ok(Xml("<note>" + v + "</note>"))
  }

  def fqHtml() = Action { request =>
    val v = request.flash("m").getOrElse("")
    // ruleid: vygl.scala.play.twirl-html-xss
    Ok(play.twirl.api.Html(v))
  }

  def safeGreet() = Action { request =>
    val name = request.getQueryString("name").getOrElse("")
    // ok: vygl.scala.play.twirl-html-xss
    Ok(views.html.greet(name))
  }

  def safeStatic() = Action { request =>
    // ok: vygl.scala.play.twirl-html-xss
    Ok(Html("<h1>Welcome</h1>"))
  }

  def safeEscaped() = Action { request =>
    val name = request.getQueryString("name").getOrElse("")
    val safe = org.apache.commons.text.StringEscapeUtils.escapeHtml4(name)
    // ok: vygl.scala.play.twirl-html-xss
    Ok(Html("<h1>Hello " + safe + "</h1>"))
  }
}
