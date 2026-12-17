package warehouse

import slick.jdbc.PostgresProfile.api._

class StockRepository(db: Database, bins: TableQuery[Bins]) {

  def listSorted(sortColumn: String) = {
    val everything = bins.result
    // ruleid: vygl.scala.slick.override-sql-interpolation
    db.run(everything.overrideSql(s"select * from bins order by $sortColumn"))
  }

  def inAisle(aisle: String) = {
    // ruleid: vygl.scala.slick.override-sql-interpolation
    db.run(bins.result.overrideSql("select * from bins where aisle = '" + aisle + "'"))
  }

  def topN(limit: Int) = {
    // ruleid: vygl.scala.slick.override-sql-interpolation
    val capped = bins.result.overrideSql(f"select * from bins limit $limit%d")
    db.run(capped)
  }

  def lockedSnapshot() = {
    // ok: vygl.scala.slick.override-sql-interpolation
    db.run(bins.result.overrideSql("select * from bins for share"))
  }

  def lockedSnapshotWide() = {
    // ok: vygl.scala.slick.override-sql-interpolation
    db.run(bins.result.overrideSql("select id, aisle, qty " + "from bins for update skip locked"))
  }

  def inAisleBound(aisle: String) = {
    // ok: vygl.scala.slick.override-sql-interpolation
    db.run(sql"select id from bins where aisle = $aisle".as[Long])
  }
}
