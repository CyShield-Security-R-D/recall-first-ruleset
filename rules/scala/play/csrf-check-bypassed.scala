package controllers

import javax.inject._
import play.api.mvc._
import play.filters.csrf._

class TransferController @Inject() (
    cc: ControllerComponents,
    csrfCheck: CSRFCheck,
    csrfAddToken: CSRFAddToken
) extends AbstractController(cc) {

  def transfer() = Action { request =>
    // ruleid: vygl.scala.play.csrf-check-bypassed
    val action = csrfCheck.withoutCheck(Action { _ => Ok("transferred") })
    Ok("done")
  }

  def update() = {
    // ruleid: vygl.scala.play.csrf-check-bypassed
    CSRF.withoutHeaderCheckAction(Action { _ => Ok("updated") })
  }

  def transferSafe() = csrfCheck {
    Action { request =>
      // ok: vygl.scala.play.csrf-check-bypassed
      Ok("transferred securely")
    }
  }
}
