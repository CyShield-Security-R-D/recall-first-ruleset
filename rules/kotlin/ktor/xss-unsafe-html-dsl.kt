import io.ktor.server.application.*
import io.ktor.server.html.*
import io.ktor.server.request.*
import io.ktor.server.routing.*
import kotlinx.html.*
import kotlinx.html.stream.createHTML

fun Route.unsafeHtmlRoutes() {
    get("/bio") {
        val bio = call.request.queryParameters["bio"]
        call.respondHtml {
            body {
                div {
                    // ruleid: vygl.kotlin.ktor.xss-unsafe-html-dsl
                    unsafe { raw(bio.toString()) }
                }
            }
        }
    }

    get("/comment") {
        val comment = call.parameters["comment"].toString()
        call.respondHtml {
            body {
                p {
                    unsafe {
                        // ruleid: vygl.kotlin.ktor.xss-unsafe-html-dsl
                        +comment
                    }
                }
            }
        }
    }

    post("/profile") {
        val about = call.receiveText()
        val page = createHTML().div {
            // ruleid: vygl.kotlin.ktor.xss-unsafe-html-dsl
            unsafe { raw(about) }
        }
        call.respondText(page)
    }

    get("/safe") {
        val name = call.request.queryParameters["name"].toString()
        call.respondHtml {
            body {
                // ok: vygl.kotlin.ktor.xss-unsafe-html-dsl
                p { +name }
            }
        }
    }

    get("/sanitized") {
        val bio = call.request.queryParameters["bio"]?.escapeHTML()
        call.respondHtml {
            body {
                // ok: vygl.kotlin.ktor.xss-unsafe-html-dsl
                div { unsafe { raw(bio.toString()) } }
            }
        }
    }
}
