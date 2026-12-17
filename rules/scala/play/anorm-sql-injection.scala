package controllers

import javax.inject._
import play.api.mvc._
import anorm._
import anorm.SQL
import anorm.SqlQuery
import anorm.BatchSql

class UserController @Inject() (cc: ControllerComponents) extends AbstractController(cc) {

  def search() = Action { request =>
    val name = request.getQueryString("name").getOrElse("")
    // ruleid: vygl.scala.play.anorm-sql-injection
    val query = SQL("SELECT * FROM users WHERE name = '" + name + "'")
    Ok(query.toString)
  }

  def lookup() = Action { request =>
    val id = request.getQueryString("id").getOrElse("0")
    // ruleid: vygl.scala.play.anorm-sql-injection
    val q = SQL("SELECT * FROM accounts WHERE id = %s".format(id))
    Ok(q.toString)
  }

  def header() = Action { request =>
    val tenant = request.headers.get("X-Tenant").getOrElse("")
    // ruleid: vygl.scala.play.anorm-sql-injection
    val q = anorm.SQL("SELECT * FROM t WHERE tenant = " + tenant)
    Ok(q.toString)
  }

  def applyForm() = Action { request =>
    val name = request.body.asFormUrlEncoded.get("name").mkString
    // ruleid: vygl.scala.play.anorm-sql-injection
    val q = SQL.apply("SELECT * FROM users WHERE name = '" + name + "'")
    Ok(q.toString)
  }

  def interp() = Action { request =>
    val email = request.getQueryString("email").getOrElse("")
    // ruleid: vygl.scala.play.anorm-sql-injection
    val q = SQL(s"SELECT * FROM users WHERE email = '$email'")
    Ok(q.toString)
  }

  def cookieSink() = Action { request =>
    val ref = request.cookies.get("ref").map(_.value).getOrElse("")
    // ruleid: vygl.scala.play.anorm-sql-injection
    val q = SqlQuery("SELECT * FROM users WHERE ref = '" + ref + "'")
    Ok(q.toString)
  }

  def batch() = Action { request =>
    val tbl = request.getQueryString("t").getOrElse("users")
    // ruleid: vygl.scala.play.anorm-sql-injection
    val b = BatchSql("INSERT INTO " + tbl + " VALUES ({a})", Seq.empty)
    Ok(b.toString)
  }

  def safeBind() = Action { request =>
    val name = request.getQueryString("name").getOrElse("")
    // ok: vygl.scala.play.anorm-sql-injection
    val q = SQL("SELECT * FROM users WHERE name = {name}").on("name" -> name)
    Ok(q.toString)
  }

  def safeConstant() = Action { request =>
    // ok: vygl.scala.play.anorm-sql-injection
    val q = SQL("SELECT * FROM users WHERE active = 1")
    Ok(q.toString)
  }
}
