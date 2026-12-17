package com.example.directory

import javax.naming.directory.{DirContext, SearchControls}
import javax.servlet.http.HttpServletRequest

class LdapService(ctx: DirContext) {

  def findUser(req: HttpServletRequest): Unit = {
    val username = req.getParameter("user")
    val filter = "(&(objectClass=person)(uid=" + username + "))"
    val controls = new SearchControls()
    // ruleid: vygl.scala.scala-stdlib.ldap-injection
    val results = ctx.search("ou=people,dc=example,dc=com", filter, controls)
    while (results.hasMore) println(results.next())
  }

  def lookupDn(req: HttpServletRequest): Unit = {
    val cn = req.getHeader("X-CN")
    // ruleid: vygl.scala.scala-stdlib.ldap-injection
    val entry = ctx.lookup("cn=" + cn + ",dc=example,dc=com")
    println(entry)
  }

  def findUserSafe(req: HttpServletRequest): Unit = {
    val raw = req.getParameter("user")
    val username = encodeForLDAP(raw)
    val filter = "(&(objectClass=person)(uid=" + username + "))"
    val controls = new SearchControls()
    // ok: vygl.scala.scala-stdlib.ldap-injection
    val results = ctx.search("ou=people,dc=example,dc=com", filter, controls)
    while (results.hasMore) println(results.next())
  }

  def encodeForLDAP(s: String): String =
    s.flatMap {
      case '*'  => "\\2a"
      case '('  => "\\28"
      case ')'  => "\\29"
      case '\\' => "\\5c"
      case c    => c.toString
    }
}
