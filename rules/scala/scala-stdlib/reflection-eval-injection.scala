package com.example.scripting

import scala.reflect.runtime.universe
import scala.tools.reflect.ToolBox
import javax.servlet.http.HttpServletRequest

object ScriptRunner {

  private val tb = universe.runtimeMirror(getClass.getClassLoader).mkToolBox()

  def evalExpr(req: HttpServletRequest): Unit = {
    val expr = req.getParameter("expr")
    // ruleid: vygl.scala.scala-stdlib.reflection-eval-injection
    val result = tb.eval(tb.parse(expr))
    println(result)
  }

  def compileSource(req: HttpServletRequest): Unit = {
    val src = req.getHeader("X-Source")
    // ruleid: vygl.scala.scala-stdlib.reflection-eval-injection
    val fn = tb.compile(tb.parse(src))
    fn()
  }

  def loadHandler(req: HttpServletRequest): Unit = {
    val cls = req.getParameter("handler")
    // ruleid: vygl.scala.scala-stdlib.reflection-eval-injection
    val instance = Class.forName(cls).newInstance()
    println(instance)
  }

  def evalSafe(): Unit = {
    // ok: vygl.scala.scala-stdlib.reflection-eval-injection
    val result = tb.eval(tb.parse("1 + 2"))
    println(result)
  }

  def loadKnown(req: HttpServletRequest): Unit = {
    val kind = req.getParameter("kind")
    val cls = kind match {
      case "json" => "com.example.JsonHandler"
      case _      => "com.example.DefaultHandler"
    }
    // ok: vygl.scala.scala-stdlib.reflection-eval-injection
    val instance = Class.forName(cls).newInstance()
    println(instance)
  }
}
