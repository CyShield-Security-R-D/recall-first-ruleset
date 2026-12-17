package com.example.proxy

import java.net.{URL, URI}
import java.net.http.{HttpClient, HttpRequest}
import javax.servlet.http.HttpServletRequest

object UrlFetcher {

  def fetch(req: HttpServletRequest): URL = {
    val target = req.getParameter("url")
    // ruleid: vygl.scala.scala-stdlib.ssrf
    new URL(target)
  }

  def fetchFq(req: HttpServletRequest): URL = {
    val target = req.getParameter("url")
    // ruleid: vygl.scala.scala-stdlib.ssrf
    new java.net.URL(target)
  }

  def fetchFromHeader(req: HttpServletRequest): String = {
    val callback = req.getHeader("X-Callback")
    // ruleid: vygl.scala.scala-stdlib.ssrf
    scala.io.Source.fromURL(callback).mkString
  }

  def fetchUri(req: HttpServletRequest): URI = {
    val raw = req.getParameter("endpoint")
    // ruleid: vygl.scala.scala-stdlib.ssrf
    java.net.URI.create(raw)
  }

  def fetchNewUri(req: HttpServletRequest): URI = {
    val raw = req.getQueryString
    // ruleid: vygl.scala.scala-stdlib.ssrf
    new URI(raw)
  }

  def fetchHttpClient(req: HttpServletRequest): HttpRequest = {
    val target = req.getHeader("X-Target")
    // ruleid: vygl.scala.scala-stdlib.ssrf
    HttpRequest.newBuilder().uri(URI.create(target)).build()
  }

  def fetchCookie(req: HttpServletRequest): String = {
    val raw = req.getCookies()(0).getValue
    // ruleid: vygl.scala.scala-stdlib.ssrf
    scala.io.Source.fromURL(raw).mkString
  }

  def fetchAllowed(req: HttpServletRequest): URL = {
    val id = req.getParameter("id")
    val safe = "https://api.internal.example.com/items/" + id.toInt
    // ok: vygl.scala.scala-stdlib.ssrf
    new URL(safe)
  }

  def fetchConstant(): URL = {
    // ok: vygl.scala.scala-stdlib.ssrf
    new URL("https://api.internal.example.com/health")
  }
}
