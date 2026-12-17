package controllers

import javax.inject._
import java.io.{File, FileInputStream}
import java.nio.file.{Files, Paths}
import play.api.mvc._

class DownloadController @Inject() (cc: ControllerComponents) extends AbstractController(cc) {

  def download() = Action { request =>
    val name = request.getQueryString("file").getOrElse("")
    // ruleid: vygl.scala.play.path-traversal
    val f = new File("/srv/uploads/" + name)
    // ruleid: vygl.scala.play.path-traversal
    Ok.sendFile(f)
  }

  def sendFileDirect() = Action { request =>
    val name = request.getQueryString("file").getOrElse("")
    // ruleid: vygl.scala.play.path-traversal
    Ok.sendFile(new File(name))
  }

  def sendPath() = Action { request =>
    val name = request.getQueryString("doc").getOrElse("")
    // ruleid: vygl.scala.play.path-traversal
    Ok.sendPath(Paths.get("/var/docs", name))
  }

  def readNio() = Action { request =>
    val name = request.getQueryString("doc").getOrElse("")
    // ruleid: vygl.scala.play.path-traversal
    val p = Paths.get("/var/docs", name)
    // ruleid: vygl.scala.play.path-traversal
    Ok(scala.io.Source.fromFile(p.toFile).mkString)
  }

  def readBytes() = Action { request =>
    val name = request.headers.get("X-Doc").getOrElse("")
    // ruleid: vygl.scala.play.path-traversal
    val bytes = Files.readAllBytes(Paths.get(name))
    Ok(bytes)
  }

  def fromHeader() = Action { request =>
    val name = request.headers("X-File")
    // ruleid: vygl.scala.play.path-traversal
    val in = new FileInputStream(name)
    in.close()
    Ok("done")
  }

  def fromCookie() = Action { request =>
    val name = request.cookies.get("path").map(_.value).getOrElse("")
    // ruleid: vygl.scala.play.path-traversal
    scala.io.Source.fromFile(name).mkString
    Ok("done")
  }

  def fromPath() = Action { request =>
    val name = request.path
    // ruleid: vygl.scala.play.path-traversal
    val f = new File("/srv/" + name)
    // ruleid: vygl.scala.play.path-traversal
    Ok.sendFile(f)
  }

  def downloadSafe() = Action { request =>
    val id = request.getQueryString("id").getOrElse("0")
    val fname = if (id == "2") "guide.pdf" else "report.pdf"
    // ok: vygl.scala.play.path-traversal
    val f = new File("/srv/uploads/" + fname)
    Ok.sendFile(f)
  }
}
