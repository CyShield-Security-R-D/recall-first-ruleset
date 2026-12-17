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

  // parse / compile on a JSON library, a date formatter or a regex are not code evaluation.
  def notEval(req: HttpServletRequest): Unit = {
    val raw = req.getParameter("v")
    // ok: vygl.scala.scala-stdlib.reflection-eval-injection
    val day = java.time.LocalDate.parse(raw)
    // ok: vygl.scala.scala-stdlib.reflection-eval-injection
    val re = java.util.regex.Pattern.compile(raw)
    // ok: vygl.scala.scala-stdlib.reflection-eval-injection
    val js = play.api.libs.json.Json.parse(raw)
  }

  // A toolbox under an uninformative name is bound by its construction.
  def unnamedToolbox(req: HttpServletRequest): Any = {
    val raw = req.getParameter("v")
    val t = scala.reflect.runtime.currentMirror.mkToolBox()
    // ruleid: vygl.scala.scala-stdlib.reflection-eval-injection
    t.eval(t.parse(raw))
  }

  // A script engine with no telling name: a var, a declared type, or looked up and used in
  // one expression.
  def unnamedEngines(req: HttpServletRequest, factory: javax.script.ScriptEngineFactory): Any = {
    val raw = req.getParameter("v")
    var e = new javax.script.ScriptEngineManager().getEngineByName("scala")
    // ruleid: vygl.scala.scala-stdlib.reflection-eval-injection
    e.eval(raw)
    val se: javax.script.ScriptEngine = factory.getScriptEngine
    // ruleid: vygl.scala.scala-stdlib.reflection-eval-injection
    se.eval(raw)
    // ruleid: vygl.scala.scala-stdlib.reflection-eval-injection
    new javax.script.ScriptEngineManager().getEngineByName("js").eval(raw)
    // An expression evaluator of some other kind is not matched by name alone.
    // ok: vygl.scala.scala-stdlib.reflection-eval-injection
    val n = rules.compile(raw)
  }
}
