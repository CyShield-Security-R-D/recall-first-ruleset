package controllers

import javax.inject._
import play.api.libs.json._
import play.api.mvc._

case class User(id: Long, name: String, email: String, isAdmin: Boolean)
case class UserInput(name: String, email: String)

class AccountController @Inject() (cc: ControllerComponents) extends AbstractController(cc) {

  implicit val userReads: Reads[User] = Json.reads[User]
  implicit val userInputReads: Reads[UserInput] = Json.reads[UserInput]

  def create() = Action(parse.json) { request =>
    // ruleid: vygl.scala.play.json-mass-assignment
    val user = request.body.as[User]
    Ok("created " + user.name)
  }

  def update() = Action(parse.json) { request =>
    // ruleid: vygl.scala.play.json-mass-assignment
    val result = request.body.validate[User]
    Ok(result.toString)
  }

  def createSafe() = Action(parse.json) { request =>
    // ok: vygl.scala.play.json-mass-assignment
    val input = request.body.as[UserInput]
    Ok("created " + input.name)
  }
}
