package dao

import scala.concurrent.Future
import slick.jdbc.PostgresProfile.api._

class AccountDao(db: Database) {

  def find(name: String): Future[Seq[String]] = {
    // ruleid: vygl.scala.play.slick-sql-interpolation
    val action = sql"SELECT email FROM accounts WHERE name = '#$name'".as[String]
    db.run(action)
  }

  def deactivate(table: String): Future[Int] = {
    // ruleid: vygl.scala.play.slick-sql-interpolation
    val action = sqlu"UPDATE #$table SET active = false"
    db.run(action)
  }

  def report(col: String): Future[Seq[String]] = {
    // ruleid: vygl.scala.play.slick-sql-interpolation
    val action = sql"""SELECT #$col FROM events ORDER BY id""".as[String]
    db.run(action)
  }

  def typed(col: String): Future[Seq[String]] = {
    // ruleid: vygl.scala.play.slick-sql-interpolation
    val action = tsql"SELECT #$col FROM events"
    db.run(action)
  }

  def findSafe(name: String): Future[Seq[String]] = {
    // ok: vygl.scala.play.slick-sql-interpolation
    val action = sql"SELECT email FROM accounts WHERE name = $name".as[String]
    db.run(action)
  }
}
