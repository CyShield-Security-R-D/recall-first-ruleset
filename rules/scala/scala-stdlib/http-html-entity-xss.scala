package com.example.akka

import akka.http.scaladsl.model._
import akka.http.scaladsl.server.Directives._

object HtmlRoutes {

  val route =
    path("greet") {
      parameter("name") { name =>
        complete {
          // ruleid: vygl.scala.scala-stdlib.http-html-entity-xss
          HttpEntity(ContentTypes.`text/html(UTF-8)`, "<h1>Hello " + name + "</h1>")
        }
      }
    } ~
    path("search") {
      parameter("q") { q =>
        // ruleid: vygl.scala.scala-stdlib.http-html-entity-xss
        complete(HttpEntity(MediaTypes.`text/html`, "<p>" + q + "</p>"))
      }
    } ~
    path("form") {
      formField("body") { body =>
        // ruleid: vygl.scala.scala-stdlib.http-html-entity-xss
        complete(HttpEntity.apply(ContentTypes.`text/html(UTF-8)`, "<div>" + body + "</div>"))
      }
    } ~
    path("safe") {
      parameter("name") { name =>
        // ok: vygl.scala.scala-stdlib.http-html-entity-xss
        complete(HttpEntity(ContentTypes.`text/html(UTF-8)`, "<h1>Hello " + org.apache.commons.text.StringEscapeUtils.escapeHtml4(name) + "</h1>"))
      }
    } ~
    path("plain") {
      parameter("q") { q =>
        // ok: vygl.scala.scala-stdlib.http-html-entity-xss
        complete(HttpEntity(ContentTypes.`text/plain(UTF-8)`, "Query: " + q))
      }
    }
}
