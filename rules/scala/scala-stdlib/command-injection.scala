package com.example.handlers

import scala.sys.process._
import javax.servlet.http.HttpServletRequest

object CommandHandlers {

  def runPing(req: HttpServletRequest): Unit = {
    val host = req.getParameter("host")
    // ruleid: vygl.scala.scala-stdlib.command-injection
    val out = ("ping -c 1 " + host).!
    println(out)
  }

  def runLookup(req: HttpServletRequest): Unit = {
    val target = req.getHeader("X-Target")
    // ruleid: vygl.scala.scala-stdlib.command-injection
    val result = s"nslookup $target".!!
    println(result)
  }

  def runProcess(req: HttpServletRequest): Unit = {
    val name = req.getParameter("name")
    // ruleid: vygl.scala.scala-stdlib.command-injection
    Process(Seq("/bin/sh", "-c", "echo " + name)).run()
  }

  def runFromStdin(): Unit = {
    val cmd = scala.io.StdIn.readLine()
    // ruleid: vygl.scala.scala-stdlib.command-injection
    val code = (cmd).!
    println(code)
  }

  def runWithLogger(req: HttpServletRequest): Unit = {
    val host = req.getParameter("host")
    val logger = ProcessLogger(println(_))
    // ruleid: vygl.scala.scala-stdlib.command-injection
    val code = ("ping " + host).!(logger)
    println(code)
  }

  def runBangBangLogger(req: HttpServletRequest): Unit = {
    val host = req.getParameter("host")
    val logger = ProcessLogger(println(_))
    // ruleid: vygl.scala.scala-stdlib.command-injection
    val out = ("dig " + host).!!(logger)
    println(out)
  }

  def runLazyLines(req: HttpServletRequest): Unit = {
    val q = req.getQueryString("q")
    // ruleid: vygl.scala.scala-stdlib.command-injection
    val lines = ("grep " + q).lazyLines
    lines.foreach(println)
  }

  def runLazyLinesBang(req: HttpServletRequest): Unit = {
    val q = req.getQueryString("q")
    // ruleid: vygl.scala.scala-stdlib.command-injection
    val lines = ("grep " + q).lazyLines_!
    lines.foreach(println)
  }

  def runLineStream(req: HttpServletRequest): Unit = {
    val q = req.getQueryString("q")
    // ruleid: vygl.scala.scala-stdlib.command-injection
    val lines = ("grep " + q).lineStream
    lines.foreach(println)
  }

  def runBangStdin(req: HttpServletRequest): Unit = {
    val name = req.getParameter("name")
    // ruleid: vygl.scala.scala-stdlib.command-injection
    val code = ("cat " + name).!<
    println(code)
  }

  def runStringToProcess(req: HttpServletRequest): Unit = {
    val cmd = req.getParameter("cmd")
    // ruleid: vygl.scala.scala-stdlib.command-injection
    stringToProcess("sh -c " + cmd).run()
  }

  def runStringSeqToProcess(req: HttpServletRequest): Unit = {
    val arg = req.getParameter("arg")
    // ruleid: vygl.scala.scala-stdlib.command-injection
    stringSeqToProcess(Seq("sh", "-c", arg)).!
  }

  def runRuntimeExec(req: HttpServletRequest): Unit = {
    val cmd = req.getParameter("cmd")
    // ruleid: vygl.scala.scala-stdlib.command-injection
    Runtime.getRuntime.exec("sh -c " + cmd)
  }

  def runProcessBuilder(req: HttpServletRequest): Unit = {
    val cmd = req.getParameter("cmd")
    // ruleid: vygl.scala.scala-stdlib.command-injection
    new ProcessBuilder("sh", "-c", cmd).start()
  }

  def runOsLibCall(req: HttpServletRequest): Unit = {
    val arg = req.getParameter("arg")
    // ruleid: vygl.scala.scala-stdlib.command-injection
    os.proc("sh", "-c", "echo " + arg).call()
  }

  def runOsLibSpawn(req: HttpServletRequest): Unit = {
    val arg = req.getParameter("arg")
    // ruleid: vygl.scala.scala-stdlib.command-injection
    os.proc("sh", "-c", arg).spawn()
  }

  def runFromEnv(): Unit = {
    val cmd = System.getenv("USER_CMD")
    // ruleid: vygl.scala.scala-stdlib.command-injection
    val out = (cmd).!!
    println(out)
  }

  def safeConstant(): Unit = {
    // ok: vygl.scala.scala-stdlib.command-injection
    val out = "uname -a".!!
    println(out)
  }

  def safeValidated(req: HttpServletRequest): Unit = {
    val countStr = req.getParameter("count")
    val count = countStr.toInt
    // ok: vygl.scala.scala-stdlib.command-injection
    Process(Seq("ping", "-c", count.toString, "127.0.0.1")).run()
  }
}
