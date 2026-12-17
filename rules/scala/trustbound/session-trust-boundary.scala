package controllers

import javax.inject._
import play.api.mvc._
import play.api.mvc.{Session, Flash}

class AuthController @Inject() (cc: ControllerComponents) extends AbstractController(cc) {

  // --- withSession: raw query string into session ---
  def login() = Action { request =>
    val user = request.getQueryString("user").getOrElse("")
    // ruleid: vygl.scala.trustbound.session-trust-boundary
    Redirect("/home").withSession("connected" -> user)
  }

  // --- withSession via request.session + (...) merge ---
  def addRole() = Action { request =>
    val role = request.getQueryString("role").getOrElse("guest")
    // ruleid: vygl.scala.trustbound.session-trust-boundary
    Ok("ok").withSession(request.session + ("role" -> role))
  }

  // --- flashing: header into flash scope ---
  def notice() = Action { request =>
    val msg = request.headers.get("X-Notice").getOrElse("")
    // ruleid: vygl.scala.trustbound.session-trust-boundary
    Redirect("/").flashing("message" -> msg)
  }

  // --- withFlash with explicit Flash() built from cookie ---
  def remember() = Action { request =>
    val theme = request.cookies.get("theme").map(_.value).getOrElse("light")
    // ruleid: vygl.scala.trustbound.session-trust-boundary
    Ok("done").withFlash("theme" -> theme)
  }

  // --- Session(Map(...)) constructed directly from form data ---
  def reset() = Action { request =>
    val form = request.body.asFormUrlEncoded
    val email = form.flatMap(_.get("email")).flatMap(_.headOption).getOrElse("")
    // ruleid: vygl.scala.trustbound.session-trust-boundary
    Ok("ok").withSession(Session(Map("email" -> email)))
  }

  // --- addingToSession (mixed Java-ish API) with header value ---
  def track() = Action { request =>
    val ref = request.getHeader("Referer")
    // ruleid: vygl.scala.trustbound.session-trust-boundary
    Ok("ok").addingToSession("ref" -> ref)
  }

  // --- safe: value comes from a validated allow-list, not the request ---
  def loginSafe() = Action { request =>
    val raw = request.getQueryString("role").getOrElse("guest")
    val role = if (raw == "admin") "admin" else "user"
    // ok: vygl.scala.trustbound.session-trust-boundary
    Redirect("/home").withSession("role" -> role)
  }

  // --- safe: storing a server-side constant, no untrusted input ---
  def loginConst() = Action { request =>
    // ok: vygl.scala.trustbound.session-trust-boundary
    Ok("welcome").withSession("connected" -> "service-account")
  }
}
