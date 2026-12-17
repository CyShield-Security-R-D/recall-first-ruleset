package com.example.config

object AppConfig {

  // ruleid: vygl.scala.scala-stdlib.hardcoded-secret
  val dbPassword: String = "S3cr3t-Prod-Pass!"

  // ruleid: vygl.scala.scala-stdlib.hardcoded-secret
  val apiKey = "sk_live_4eC39HqLyjWDarjtT1zdp7dc"

  // ruleid: vygl.scala.scala-stdlib.hardcoded-secret
  var authToken = "ghp_16C7e42F292c6912E7710c838347Ae178B4a"

  // ok: vygl.scala.scala-stdlib.hardcoded-secret
  val dbPasswordFromEnv: String = sys.env("DB_PASSWORD")

  // ok: vygl.scala.scala-stdlib.hardcoded-secret
  val apiKeyRef = sys.env.getOrElse("API_KEY", "")

  // ok: vygl.scala.scala-stdlib.hardcoded-secret
  val maxRetries = 5
}
