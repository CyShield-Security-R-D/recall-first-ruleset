package repo

import doobie._
import doobie.implicits._

class EventRepo {

  def byColumn(col: String): Fragment = {
    // ruleid: vygl.scala.scala-stdlib.doobie-fragment-const
    val order = Fragment.const("ORDER BY " + col)
    sql"SELECT * FROM events " ++ order
  }

  def byTable(table: String): Fragment = {
    // ruleid: vygl.scala.scala-stdlib.doobie-fragment-const
    val from = Fragment.const0(s"FROM $table")
    sql"SELECT * " ++ from
  }

  def viaApply(filter: String): Fragment = {
    // ruleid: vygl.scala.scala-stdlib.doobie-fragment-const
    val f = Fragment.apply("WHERE " + filter)
    sql"SELECT * FROM events " ++ f
  }

  def fullyQualified(col: String): Fragment = {
    // ruleid: vygl.scala.scala-stdlib.doobie-fragment-const
    val order = doobie.Fragment.const("ORDER BY " + col)
    sql"SELECT * FROM events " ++ order
  }

  def safeConstant(): Fragment = {
    // ok: vygl.scala.scala-stdlib.doobie-fragment-const
    val order = Fragment.const("ORDER BY id ASC")
    sql"SELECT * FROM events " ++ order
  }

  def safeBind(name: String): Fragment = {
    // ok: vygl.scala.scala-stdlib.doobie-fragment-const
    sql"SELECT * FROM users WHERE name = $name"
  }
}
