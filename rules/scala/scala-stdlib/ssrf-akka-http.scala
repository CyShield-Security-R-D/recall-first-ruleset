package com.example.akkahttp

import akka.actor.ActorSystem
import akka.http.scaladsl.Http
import akka.http.scaladsl.model.{HttpRequest, Uri}
import javax.servlet.http.HttpServletRequest

object AkkaFetcher {

  implicit val system: ActorSystem = ActorSystem("client")

  def fetch(servletReq: HttpServletRequest) = {
    val target = servletReq.getParameter("url")
    // ruleid: vygl.scala.scala-stdlib.ssrf-akka-http
    val request = HttpRequest(uri = target)
    // ruleid: vygl.scala.scala-stdlib.ssrf-akka-http
    Http().singleRequest(request)
  }

  def fetchPositional(servletReq: HttpServletRequest) = {
    val target = servletReq.getHeader("X-Target")
    // ruleid: vygl.scala.scala-stdlib.ssrf-akka-http
    val request = HttpRequest(target)
    // ruleid: vygl.scala.scala-stdlib.ssrf-akka-http
    Http().singleRequest(request)
  }

  def fetchUri(servletReq: HttpServletRequest): Uri = {
    val target = servletReq.getQueryString
    // ruleid: vygl.scala.scala-stdlib.ssrf-akka-http
    Uri(target)
  }

  def fetchSingleRequest(servletReq: HttpServletRequest) = {
    val target = servletReq.getParameter("u")
    // ruleid: vygl.scala.scala-stdlib.ssrf-akka-http
    Http().singleRequest(HttpRequest(uri = target))
  }

  def safeFixed() = {
    // ok: vygl.scala.scala-stdlib.ssrf-akka-http
    val request = HttpRequest(uri = "https://api.internal.example.com/health")
    Http().singleRequest(request)
  }
}
