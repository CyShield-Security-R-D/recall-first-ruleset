package com.example.web

import javax.servlet.http.{HttpServletRequest, HttpServletResponse}

object RedirectServlet {

  val allowedPaths = Map("home" -> "/dashboard", "profile" -> "/account")

  def redirect(req: HttpServletRequest, resp: HttpServletResponse): Unit = {
    val next = req.getParameter("next")
    // ruleid: vygl.scala.scala-stdlib.open-redirect
    resp.sendRedirect(next)
  }

  def redirectHeader(req: HttpServletRequest, resp: HttpServletResponse): Unit = {
    val target = req.getHeader("X-Return-To")
    // ruleid: vygl.scala.scala-stdlib.open-redirect
    resp.setHeader("Location", target)
  }

  def redirectSafe(req: HttpServletRequest, resp: HttpServletResponse): Unit = {
    val key = req.getParameter("next")
    val path = allowedPaths(key)
    // ok: vygl.scala.scala-stdlib.open-redirect
    resp.sendRedirect(path)
  }

  def redirectFixed(resp: HttpServletResponse): Unit = {
    // ok: vygl.scala.scala-stdlib.open-redirect
    resp.sendRedirect("/login")
  }
}
