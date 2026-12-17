class Config {
    // ruleid: vygl.kotlin.kotlin-stdlib.hardcoded-secret
    val password: String = "S3cr3tP@ssw0rd2024"

    // ruleid: vygl.kotlin.kotlin-stdlib.hardcoded-secret
    private val apiKey = "sk_live_4eC39HqLyjWDarjtT1zdp7dc"

    // ruleid: vygl.kotlin.kotlin-stdlib.hardcoded-secret
    var authToken: String = "ghp_16C7e42F292c6912E7710c838347Ae178B4a"

    // ruleid: vygl.kotlin.kotlin-stdlib.hardcoded-secret
    const val SECRET_KEY = "a3f9b2c8d7e1f0a6b4c2d8e9f1a0b3c5"

    // ok: vygl.kotlin.kotlin-stdlib.hardcoded-secret
    val passwordFromEnv: String = System.getenv("DB_PASSWORD")

    // ok: vygl.kotlin.kotlin-stdlib.hardcoded-secret
    val apiKeyPlaceholder = "your_api_key_here"

    // ok: vygl.kotlin.kotlin-stdlib.hardcoded-secret
    val timeout = 30
}
