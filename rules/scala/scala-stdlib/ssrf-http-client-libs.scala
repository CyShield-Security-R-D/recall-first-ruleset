package com.example.httpclients

import org.apache.http.client.methods.{HttpGet, HttpPost}
import okhttp3.Request
import javax.servlet.http.HttpServletRequest

object ClientFetcher {

  def apacheGet(req: HttpServletRequest): HttpGet = {
    val target = req.getParameter("url")
    // ruleid: vygl.scala.scala-stdlib.ssrf-http-client-libs
    new HttpGet(target)
  }

  def apachePost(req: HttpServletRequest): HttpPost = {
    val target = req.getHeader("X-Target")
    // ruleid: vygl.scala.scala-stdlib.ssrf-http-client-libs
    new org.apache.http.client.methods.HttpPost(target)
  }

  def okhttp(req: HttpServletRequest): Request = {
    val target = req.getParameter("url")
    // ruleid: vygl.scala.scala-stdlib.ssrf-http-client-libs
    new Request.Builder().url(target).build()
  }

  def requestsScala(req: HttpServletRequest): String = {
    val target = req.getQueryString
    // ruleid: vygl.scala.scala-stdlib.ssrf-http-client-libs
    requests.get(target).text()
  }

  def requestsScalaPost(req: HttpServletRequest): String = {
    val target = req.getHeader("X-Hook")
    // ruleid: vygl.scala.scala-stdlib.ssrf-http-client-libs
    requests.post(target, data = "ping").text()
  }

  def dispatch(req: HttpServletRequest): Any = {
    val target = req.getParameter("svc")
    // ruleid: vygl.scala.scala-stdlib.ssrf-http-client-libs
    url(target)
  }

  def safeConstant(): HttpGet = {
    // ok: vygl.scala.scala-stdlib.ssrf-http-client-libs
    new HttpGet("https://api.internal.example.com/health")
  }

  def safeAllowlisted(req: HttpServletRequest): String = {
    val id = req.getParameter("id")
    val u = "https://api.internal.example.com/items/" + id.toInt
    // ok: vygl.scala.scala-stdlib.ssrf-http-client-libs
    requests.get(u).text()
  }
}
