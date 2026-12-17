package com.example.web

import javax.servlet.http.{HttpServletRequest, HttpServletResponse}
import org.apache.commons.text.StringEscapeUtils
import scala.xml.Unparsed

object SearchServlet {

  def handle(req: HttpServletRequest, resp: HttpServletResponse): Unit = {
    val q = req.getParameter("q")
    resp.setContentType("text/html")
    // ruleid: vygl.scala.scala-stdlib.reflected-xss
    resp.getWriter().write("<h1>Results for " + q + "</h1>")
  }

  def greet(req: HttpServletRequest, resp: HttpServletResponse): Unit = {
    val name = req.getHeader("X-Name")
    val out = resp.getWriter()
    // ruleid: vygl.scala.scala-stdlib.reflected-xss
    out.println(s"<p>Hello $name</p>")
  }

  def append(req: HttpServletRequest, resp: HttpServletResponse): Unit = {
    val q = req.getParameter("q")
    // ruleid: vygl.scala.scala-stdlib.reflected-xss
    resp.getWriter().append("<div>" + q + "</div>")
  }

  def format(req: HttpServletRequest, resp: HttpServletResponse): Unit = {
    val q = req.getQueryString
    // ruleid: vygl.scala.scala-stdlib.reflected-xss
    resp.getWriter().format("<p>%s</p>", q)
  }

  def stream(req: HttpServletRequest, resp: HttpServletResponse): Unit = {
    val uri = req.getRequestURI()
    // ruleid: vygl.scala.scala-stdlib.reflected-xss
    resp.getOutputStream().print("<p>" + uri + "</p>")
  }

  def unparsed(req: HttpServletRequest, resp: HttpServletResponse): Unit = {
    val name = req.getParameter("name")
    // ruleid: vygl.scala.scala-stdlib.reflected-xss
    val node = Unparsed("<b>" + name + "</b>")
    println(node)
  }

  def handleSafe(req: HttpServletRequest, resp: HttpServletResponse): Unit = {
    val q = req.getParameter("q")
    val safe = StringEscapeUtils.escapeHtml4(q)
    resp.setContentType("text/html")
    // ok: vygl.scala.scala-stdlib.reflected-xss
    resp.getWriter().write("<h1>Results for " + safe + "</h1>")
  }

  def handleNumeric(req: HttpServletRequest, resp: HttpServletResponse): Unit = {
    val page = req.getParameter("page").toInt
    // ok: vygl.scala.scala-stdlib.reflected-xss
    resp.getWriter().write(s"<p>Page $page</p>")
  }
}
