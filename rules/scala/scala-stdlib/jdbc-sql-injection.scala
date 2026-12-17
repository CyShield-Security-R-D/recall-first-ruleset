package com.example.dao

import java.sql.Connection
import javax.persistence.EntityManager
import org.hibernate.Session
import javax.servlet.http.HttpServletRequest

class UserDao(conn: Connection, em: EntityManager, session: Session) {

  def findByName(req: HttpServletRequest): Unit = {
    val name = req.getParameter("name")
    val stmt = conn.createStatement()
    // ruleid: vygl.scala.scala-stdlib.jdbc-sql-injection
    val rs = stmt.executeQuery("SELECT * FROM users WHERE name = '" + name + "'")
    while (rs.next()) println(rs.getString(1))
  }

  def deleteById(req: HttpServletRequest): Unit = {
    val id = req.getParameter("id")
    val stmt = conn.createStatement()
    // ruleid: vygl.scala.scala-stdlib.jdbc-sql-injection
    stmt.executeUpdate(s"DELETE FROM users WHERE id = $id")
  }

  def bigUpdate(req: HttpServletRequest): Unit = {
    val flag = req.getHeader("X-Flag")
    val stmt = conn.createStatement()
    // ruleid: vygl.scala.scala-stdlib.jdbc-sql-injection
    stmt.executeLargeUpdate("UPDATE users SET flag = " + flag)
  }

  def rawExecute(req: HttpServletRequest): Unit = {
    val cmd = req.getHeader("X-Cmd")
    val stmt = conn.createStatement()
    // ruleid: vygl.scala.scala-stdlib.jdbc-sql-injection
    stmt.execute("DROP TABLE " + cmd)
  }

  def batched(req: HttpServletRequest): Unit = {
    val v = req.getParameter("v")
    val stmt = conn.createStatement()
    // ruleid: vygl.scala.scala-stdlib.jdbc-sql-injection
    stmt.addBatch("INSERT INTO log VALUES ('" + v + "')")
  }

  def prepareDynamic(req: HttpServletRequest): Unit = {
    val col = req.getHeader("X-Sort")
    // ruleid: vygl.scala.scala-stdlib.jdbc-sql-injection
    conn.prepareStatement("SELECT * FROM users ORDER BY " + col).executeQuery()
  }

  def callDynamic(req: HttpServletRequest): Unit = {
    val proc = req.getParameter("proc")
    // ruleid: vygl.scala.scala-stdlib.jdbc-sql-injection
    conn.prepareCall("{call " + proc + "()}").execute()
  }

  def jpaNative(req: HttpServletRequest): Unit = {
    val name = req.getParameter("name")
    // ruleid: vygl.scala.scala-stdlib.jdbc-sql-injection
    val q = em.createNativeQuery("SELECT * FROM users WHERE name = '" + name + "'")
    q.getResultList()
  }

  def jpaQuery(req: HttpServletRequest): Unit = {
    val name = req.getParameter("name")
    // ruleid: vygl.scala.scala-stdlib.jdbc-sql-injection
    val q = em.createQuery("FROM User WHERE name = '" + name + "'")
    q.getResultList()
  }

  def hibernate(req: HttpServletRequest): Unit = {
    val name = req.getParameter("name")
    // ruleid: vygl.scala.scala-stdlib.jdbc-sql-injection
    val q = session.createSQLQuery("SELECT * FROM users WHERE name = '" + name + "'")
    q.list()
  }

  def fromStdin(): Unit = {
    val name = scala.io.StdIn.readLine()
    val stmt = conn.createStatement()
    // ruleid: vygl.scala.scala-stdlib.jdbc-sql-injection
    stmt.executeQuery("SELECT * FROM users WHERE name = '" + name + "'")
  }

  def findByNameSafe(req: HttpServletRequest): Unit = {
    val name = req.getParameter("name")
    // ok: vygl.scala.scala-stdlib.jdbc-sql-injection
    val ps = conn.prepareStatement("SELECT * FROM users WHERE name = ?")
    ps.setString(1, name)
    ps.executeQuery()
  }

  def findByIdValidated(req: HttpServletRequest): Unit = {
    val id = req.getParameter("id").toInt
    val stmt = conn.createStatement()
    // ok: vygl.scala.scala-stdlib.jdbc-sql-injection
    stmt.executeQuery(s"SELECT * FROM users WHERE id = $id")
  }

  // execute(...) on an executor or a command bus is not a SQL statement.
  def notSql(req: HttpServletRequest, commandBus: CommandBus): Unit = {
    val v = req.getParameter("v")
    // ok: vygl.scala.scala-stdlib.jdbc-sql-injection
    commandBus.execute(v)
  }

  def chainedStatement(req: HttpServletRequest): Unit = {
    val v = req.getParameter("v")
    // ruleid: vygl.scala.scala-stdlib.jdbc-sql-injection
    conn.createStatement().execute("DROP TABLE " + v)
  }

  // A statement under an uninformative name is bound by where it came from.
  def unnamedStatement(req: HttpServletRequest): Unit = {
    val v = req.getParameter("v")
    val s = conn.createStatement()
    // ruleid: vygl.scala.scala-stdlib.jdbc-sql-injection
    s.execute("DROP TABLE " + v)
  }

  // ... also when it is a var, built without parentheses, or a parameter typed as a statement.
  def moreStatements(req: HttpServletRequest, s: java.sql.Statement, pool: java.util.concurrent.Executor): Unit = {
    val v = req.getParameter("v")
    var q = conn.createStatement
    // ruleid: vygl.scala.scala-stdlib.jdbc-sql-injection
    q.execute("DROP TABLE " + v)
    // ruleid: vygl.scala.scala-stdlib.jdbc-sql-injection
    s.addBatch("DROP TABLE " + v)
    // ok: vygl.scala.scala-stdlib.jdbc-sql-injection
    pool.execute(new Runnable { def run(): Unit = println(v) })
  }
}
