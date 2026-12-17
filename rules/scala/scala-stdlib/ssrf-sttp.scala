package com.example.sttpclient

import sttp.client3._
import sttp.model.Uri
import javax.servlet.http.HttpServletRequest

object SttpFetcher {

  val backend = HttpURLConnectionBackend()

  def fetchGet(req: HttpServletRequest): String = {
    val target = req.getParameter("url")
    // ruleid: vygl.scala.scala-stdlib.ssrf-sttp
    val uri = Uri.parse(target).toOption.get
    // ruleid: vygl.scala.scala-stdlib.ssrf-sttp
    val request = basicRequest.get(uri)
    request.send(backend).body.toString
  }

  def fetchPost(req: HttpServletRequest): String = {
    val target = req.getHeader("X-Hook")
    // ruleid: vygl.scala.scala-stdlib.ssrf-sttp
    val uri = Uri.unsafeParse(target)
    // ruleid: vygl.scala.scala-stdlib.ssrf-sttp
    val request = basicRequest.post(uri)
    request.send(backend).body.toString
  }

  def parseUri(req: HttpServletRequest): Uri = {
    val target = req.getQueryString
    // ruleid: vygl.scala.scala-stdlib.ssrf-sttp
    Uri.parse(target).toOption.get
  }

  def quickGet(req: HttpServletRequest): String = {
    val target = req.getParameter("u")
    // ruleid: vygl.scala.scala-stdlib.ssrf-sttp
    val uri = Uri.unsafeParse(target)
    // ruleid: vygl.scala.scala-stdlib.ssrf-sttp
    quickRequest.get(uri).send(backend).body
  }

  def safeFixed(): String = {
    val uri = Uri.unsafeParse("https://api.internal.example.com/health")
    // ok: vygl.scala.scala-stdlib.ssrf-sttp
    val request = basicRequest.get(uri)
    request.send(backend).body.toString
  }
}
