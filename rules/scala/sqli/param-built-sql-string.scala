package helpdesk

import java.sql.Connection

class TicketDao(conn: Connection) {

  def byAssignee(assignee: String) = {
    val st = conn.createStatement()
    // ruleid: vygl.scala.sqli.param-built-sql-string
    st.executeQuery("SELECT id, title FROM tickets WHERE assignee = '" + assignee + "'")
  }

  def close(ticketId: String): Int = {
    val st = conn.createStatement()
    // ruleid: vygl.scala.sqli.param-built-sql-string
    st.executeUpdate(s"UPDATE tickets SET state = 'closed' WHERE id = $ticketId")
  }

  def purge(queue: String): Boolean = {
    val st = conn.createStatement()
    // ruleid: vygl.scala.sqli.param-built-sql-string
    st.execute(String.format("DELETE FROM tickets WHERE queue = '%s'", queue))
  }

  def tagAll(tags: Seq[String]): Unit = {
    val st = conn.createStatement()
    val text = new StringBuilder("INSERT INTO tags(name) VALUES ")
    tags.foreach(t => text.append("('").append(t).append("'),"))
    // ruleid: vygl.scala.sqli.param-built-sql-string
    st.addBatch(text.toString)
  }

  def countOpen(): Int = {
    val st = conn.createStatement()
    // ok: vygl.scala.sqli.param-built-sql-string
    val rows = st.executeQuery("SELECT count(*) FROM tickets WHERE state = 'open'")
    if (rows.next()) rows.getInt(1) else 0
  }

  def archiveOld(): Int = {
    val st = conn.createStatement()
    // ok: vygl.scala.sqli.param-built-sql-string
    st.executeUpdate("UPDATE tickets SET archived = true " + "WHERE closed_at < now() - interval '1 year'")
  }

  def byAssigneeBound(assignee: String) = {
    val ps = conn.prepareStatement("SELECT id, title FROM tickets WHERE assignee = ?")
    ps.setString(1, assignee)
    // ok: vygl.scala.sqli.param-built-sql-string
    ps.executeQuery()
  }
}
