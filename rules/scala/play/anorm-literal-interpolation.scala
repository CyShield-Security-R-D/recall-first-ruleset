package controllers

import javax.inject._
import play.api.mvc._
import anorm._

class ReportController @Inject() (cc: ControllerComponents) extends AbstractController(cc) {

  def byColumn() = Action { request =>
    val sortCol = request.getQueryString("sort").getOrElse("id")
    // ruleid: vygl.scala.play.anorm-literal-interpolation
    val rows = SQL"SELECT * FROM users ORDER BY #$sortCol".as(SqlParser.scalar[String].*)
    Ok(rows.mkString)
  }

  def byTable() = Action { request =>
    val table = request.getQueryString("t").getOrElse("users")
    // ruleid: vygl.scala.play.anorm-literal-interpolation
    val rows = SQL"SELECT count(*) FROM #$table WHERE active = 1".as(SqlParser.scalar[Long].single)
    Ok(rows.toString)
  }

  def tripleQuoted() = Action { request =>
    val col = request.getQueryString("c").getOrElse("id")
    // ruleid: vygl.scala.play.anorm-literal-interpolation
    val rows = SQL"""SELECT #$col FROM events ORDER BY id""".as(SqlParser.scalar[String].*)
    Ok(rows.mkString)
  }

  def safeBind() = Action { request =>
    val name = request.getQueryString("name").getOrElse("")
    // ok: vygl.scala.play.anorm-literal-interpolation
    val rows = SQL"SELECT * FROM users WHERE name = $name".as(SqlParser.scalar[String].*)
    Ok(rows.mkString)
  }
}
