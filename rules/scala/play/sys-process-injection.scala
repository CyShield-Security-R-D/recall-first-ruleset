package controllers

import javax.inject._
import play.api.mvc._
import scala.sys.process._

class OpsController @Inject() (cc: ControllerComponents) extends AbstractController(cc) {

  def ping() = Action { request =>
    val host = request.getQueryString("host").getOrElse("localhost")
    // ruleid: vygl.scala.play.sys-process-injection
    val out = ("ping -c 1 " + host).!!
    Ok(out)
  }

  def archive() = Action { request =>
    val path = request.getQueryString("path").getOrElse("/tmp")
    // ruleid: vygl.scala.play.sys-process-injection
    val rc = Seq("sh", "-c", "tar czf backup.tgz " + path).!
    Ok(rc.toString)
  }

  def run() = Action { request =>
    val cmd = request.getQueryString("cmd").getOrElse("")
    // ruleid: vygl.scala.play.sys-process-injection
    val rc = Process(cmd).!
    Ok(rc.toString)
  }

  def runRunMethod() = Action { request =>
    val cmd = request.getQueryString("cmd").getOrElse("")
    // ruleid: vygl.scala.play.sys-process-injection
    Process(cmd).run()
    Ok("started")
  }

  def lazyLines() = Action { request =>
    val q = request.getQueryString("q").getOrElse("")
    // ruleid: vygl.scala.play.sys-process-injection
    val lines = ("grep " + q).lazyLines
    Ok(lines.mkString("\n"))
  }

  def lineStream() = Action { request =>
    val q = request.getQueryString("q").getOrElse("")
    // ruleid: vygl.scala.play.sys-process-injection
    val lines = ("grep " + q).lineStream
    Ok(lines.mkString("\n"))
  }

  def bangLogger() = Action { request =>
    val host = request.getQueryString("host").getOrElse("localhost")
    val logger = ProcessLogger(println(_))
    // ruleid: vygl.scala.play.sys-process-injection
    val rc = ("ping " + host).!(logger)
    Ok(rc.toString)
  }

  def fromBody() = Action { request =>
    val cmd = request.body.asText.getOrElse("")
    // ruleid: vygl.scala.play.sys-process-injection
    val rc = ("sh -c " + cmd).!
    Ok(rc.toString)
  }

  def fromHeader() = Action { request =>
    val target = request.headers.get("X-Target").getOrElse("")
    // ruleid: vygl.scala.play.sys-process-injection
    val out = ("nslookup " + target).!!
    Ok(out)
  }

  def runtimeExec() = Action { request =>
    val cmd = request.getQueryString("cmd").getOrElse("")
    // ruleid: vygl.scala.play.sys-process-injection
    Runtime.getRuntime.exec("sh -c " + cmd)
    Ok("ok")
  }

  def osLib() = Action { request =>
    val arg = request.getQueryString("arg").getOrElse("")
    // ruleid: vygl.scala.play.sys-process-injection
    os.proc("sh", "-c", "echo " + arg).call()
    Ok("ok")
  }

  def pingSafe() = Action { request =>
    val host = request.getQueryString("host").getOrElse("localhost")
    // ok: vygl.scala.play.sys-process-injection
    val out = Seq("ping", "-c", "1", host).!!
    Ok(out)
  }
}
