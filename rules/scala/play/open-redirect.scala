package controllers

import javax.inject._
import play.api.mvc._

class AuthController @Inject() (cc: ControllerComponents) extends AbstractController(cc) {

  def login() = Action { request =>
    val next = request.getQueryString("next").getOrElse("/")
    // ruleid: vygl.scala.play.open-redirect
    Redirect(next)
  }

  def afterLogout() = Action { request =>
    val back = request.getQueryString("returnTo").getOrElse("/")
    // ruleid: vygl.scala.play.open-redirect
    SeeOther(back)
  }

  def safeRedirect() = Action { request =>
    val target = request.getQueryString("next").getOrElse("home")
    val path = if (target == "settings") "/settings" else "/home"
    // ok: vygl.scala.play.open-redirect
    Redirect(path)
  }
}
