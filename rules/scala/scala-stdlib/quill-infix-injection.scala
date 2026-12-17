package repo

import io.getquill._

class PersonRepo(ctx: PostgresJdbcContext[SnakeCase]) {
  import ctx._

  def orderBy(col: String) = {
    // ruleid: vygl.scala.scala-stdlib.quill-infix-injection
    val q = quote { infix"SELECT * FROM person ORDER BY #$col".as[Query[String]] }
    run(q)
  }

  def fromTable(table: String) = {
    // ruleid: vygl.scala.scala-stdlib.quill-infix-injection
    val q = quote { sql"SELECT count(*) FROM #$table".as[Query[Long]] }
    run(q)
  }

  def tripleQuoted(col: String) = {
    // ruleid: vygl.scala.scala-stdlib.quill-infix-injection
    val q = quote { infix"""SELECT #$col FROM person""".as[Query[String]] }
    run(q)
  }

  def safeBind(name: String) = {
    // ok: vygl.scala.scala-stdlib.quill-infix-injection
    val q = quote { sql"SELECT * FROM person WHERE name = $name".as[Query[String]] }
    run(q)
  }
}
