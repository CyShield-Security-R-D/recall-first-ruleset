package dao

import scalikejdbc._
import scalikejdbc.SQLSyntax

class OrderDao {

  def orderBy(req: { def getParameter(s: String): String }): Unit = {
    val col = req.getParameter("sort")
    // ruleid: vygl.scala.scala-stdlib.scalikejdbc-sql-injection
    val syntax = SQLSyntax.createUnsafely("ORDER BY " + col)
    DB.readOnly { implicit s => sql"SELECT * FROM orders $syntax".map(_.toMap).list.apply() }
  }

  def fromInterp(table: String): Unit = {
    // ruleid: vygl.scala.scala-stdlib.scalikejdbc-sql-injection
    val syntax = SQLSyntax.createUnsafely(s"FROM $table")
    DB.readOnly { implicit s => sql"SELECT * $syntax".map(_.toMap).list.apply() }
  }

  def viaApply(col: String): Unit = {
    // ruleid: vygl.scala.scala-stdlib.scalikejdbc-sql-injection
    val syntax = SQLSyntax.apply("ORDER BY " + col)
    DB.readOnly { implicit s => sql"SELECT * FROM t $syntax".map(_.toMap).list.apply() }
  }

  def safeConstant(): Unit = {
    // ok: vygl.scala.scala-stdlib.scalikejdbc-sql-injection
    val syntax = SQLSyntax.createUnsafely("ORDER BY id ASC")
    DB.readOnly { implicit s => sql"SELECT * FROM orders $syntax".map(_.toMap).list.apply() }
  }

  def safeInterp(name: String): Unit = {
    // ok: vygl.scala.scala-stdlib.scalikejdbc-sql-injection
    DB.readOnly { implicit s => sql"SELECT * FROM users WHERE name = $name".map(_.toMap).list.apply() }
  }
}
