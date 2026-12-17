package com.example.files

import java.io.{File, FileInputStream, FileOutputStream, FileReader, FileWriter, RandomAccessFile}
import java.nio.file.{Files, Paths, Path}
import javax.servlet.http.HttpServletRequest

object FileServer {

  val baseDir = "/var/www/uploads"
  val allowed = Map("readme" -> "readme.txt", "license" -> "LICENSE")

  def newFile(req: HttpServletRequest): String = {
    val name = req.getParameter("file")
    // ruleid: vygl.scala.scala-stdlib.path-traversal
    val f = new File(baseDir, name)
    f.getAbsolutePath
  }

  def fileInputStream(req: HttpServletRequest): Unit = {
    val name = req.getParameter("file")
    // ruleid: vygl.scala.scala-stdlib.path-traversal
    val in = new FileInputStream(name)
    in.close()
  }

  def fileOutputStream(req: HttpServletRequest): Unit = {
    val name = req.getHeader("X-Out")
    // ruleid: vygl.scala.scala-stdlib.path-traversal
    val out = new FileOutputStream(name)
    out.close()
  }

  def fileReader(req: HttpServletRequest): Unit = {
    val name = req.getQueryString("f")
    // ruleid: vygl.scala.scala-stdlib.path-traversal
    val r = new FileReader(name)
    r.close()
  }

  def fileWriter(req: HttpServletRequest): Unit = {
    val name = req.getParameter("f")
    // ruleid: vygl.scala.scala-stdlib.path-traversal
    val w = new FileWriter(name)
    w.close()
  }

  def randomAccess(req: HttpServletRequest): Unit = {
    val name = req.getParameter("f")
    // ruleid: vygl.scala.scala-stdlib.path-traversal
    val raf = new RandomAccessFile(name, "r")
    raf.close()
  }

  def sourceFromFile(req: HttpServletRequest): String = {
    val path = req.getParameter("path")
    // ruleid: vygl.scala.scala-stdlib.path-traversal
    scala.io.Source.fromFile(path).mkString
  }

  def pathsGet(req: HttpServletRequest): String = {
    val name = req.getHeader("X-Doc")
    // ruleid: vygl.scala.scala-stdlib.path-traversal
    val p = Paths.get(baseDir, name)
    p.toString
  }

  def pathOf(req: HttpServletRequest): String = {
    val name = req.getParameter("doc")
    // ruleid: vygl.scala.scala-stdlib.path-traversal
    val p = Path.of(name)
    p.toString
  }

  def filesReadAllBytes(req: HttpServletRequest): Array[Byte] = {
    val name = req.getParameter("file")
    // ruleid: vygl.scala.scala-stdlib.path-traversal
    val p = Paths.get(baseDir, name)
    // ruleid: vygl.scala.scala-stdlib.path-traversal
    Files.readAllBytes(p)
  }

  def filesReadString(req: HttpServletRequest): String = {
    val name = req.getQueryString("f")
    // ruleid: vygl.scala.scala-stdlib.path-traversal
    Files.readString(Paths.get(name))
  }

  def filesNewInputStream(req: HttpServletRequest): Unit = {
    val name = req.getParameter("f")
    // ruleid: vygl.scala.scala-stdlib.path-traversal
    val in = Files.newInputStream(Paths.get(name))
    in.close()
  }

  def filesNewBufferedWriter(req: HttpServletRequest): Unit = {
    val name = req.getHeader("X-Out")
    // ruleid: vygl.scala.scala-stdlib.path-traversal
    val w = Files.newBufferedWriter(Paths.get(name))
    w.close()
  }

  def filesWrite(req: HttpServletRequest): Unit = {
    val name = req.getParameter("f")
    val data = "x".getBytes
    // ruleid: vygl.scala.scala-stdlib.path-traversal
    Files.write(Paths.get(name), data)
  }

  def filesDelete(req: HttpServletRequest): Unit = {
    val name = req.getParameter("f")
    // ruleid: vygl.scala.scala-stdlib.path-traversal
    Files.delete(Paths.get(name))
  }

  def filesLines(req: HttpServletRequest): Unit = {
    val name = req.getParameter("f")
    // ruleid: vygl.scala.scala-stdlib.path-traversal
    Files.lines(Paths.get(name))
  }

  def osLibRead(req: HttpServletRequest): String = {
    val name = req.getParameter("f")
    // ruleid: vygl.scala.scala-stdlib.path-traversal
    os.read(os.Path(name))
  }

  def osLibWrite(req: HttpServletRequest): Unit = {
    val name = req.getParameter("f")
    // ruleid: vygl.scala.scala-stdlib.path-traversal
    os.write.over(os.Path(name), "data")
  }

  def stdinRead(): String = {
    val name = scala.io.StdIn.readLine()
    // ruleid: vygl.scala.scala-stdlib.path-traversal
    scala.io.Source.fromFile(name).mkString
  }

  def readFixed(): String = {
    // ok: vygl.scala.scala-stdlib.path-traversal
    scala.io.Source.fromFile(new File(baseDir, "readme.txt")).mkString
  }

  def readConfigured(): String = {
    val name = "license.txt"
    // ok: vygl.scala.scala-stdlib.path-traversal
    scala.io.Source.fromFile(new File(baseDir, name)).mkString
  }
}
