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

  // get / put on a Map or cache are not outbound HTTP requests.
  def notHttp(req: HttpServletRequest, settings: scala.collection.mutable.Map[String, String]): String = {
    val key = req.getParameter("key")
    // ok: vygl.scala.scala-stdlib.ssrf-sttp
    val v = settings.get(key)
    // ok: vygl.scala.scala-stdlib.ssrf-sttp
    settings.put(key, "seen")
    v.getOrElse("")
  }

  def chainedBuilder(req: HttpServletRequest): String = {
    val target = req.getParameter("url")
    // ruleid: vygl.scala.scala-stdlib.ssrf-sttp
    val uri = Uri.unsafeParse(target)
    // ruleid: vygl.scala.scala-stdlib.ssrf-sttp
    basicRequest.header("X-Trace", "1").get(uri).send(backend).body.toString
  }

  // A request builder under an uninformative name is bound by the sttp base request it derives from.
  def unnamedBuilder(req: HttpServletRequest): String = {
    val target = req.getParameter("url")
    // ruleid: vygl.scala.scala-stdlib.ssrf-sttp
    val uri = Uri.unsafeParse(target)
    val base = basicRequest.header("X-Trace", "1")
    // ruleid: vygl.scala.scala-stdlib.ssrf-sttp
    base.get(uri).send(backend).body.toString
  }

  // A request value with no telling name (var, derived, or a typed parameter) is bound by the
  // uri"..." argument that only the sttp verbs take.
  def uriInterpolated(req: HttpServletRequest, tmpl: RequestT[Empty, Either[String, String], Any]): String = {
    val target = req.getParameter("target")
    var b = quickRequest
    // ruleid: vygl.scala.scala-stdlib.ssrf-sttp
    b.get(uri"$target").send(backend)
    // ruleid: vygl.scala.scala-stdlib.ssrf-sttp
    tmpl.post(uri"https://$target/hook").send(backend).body.toString
  }

  def mapLookupIsNotARequest(req: HttpServletRequest, cache: scala.collection.mutable.Map[String, String]): String = {
    val key = req.getParameter("key")
    // ok: vygl.scala.scala-stdlib.ssrf-sttp
    cache.get(key).getOrElse("")
  }
}
