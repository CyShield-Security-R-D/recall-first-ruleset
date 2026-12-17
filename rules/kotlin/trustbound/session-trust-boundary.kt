import javax.servlet.http.HttpServletRequest
import javax.servlet.http.HttpSession
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.PathVariable
import org.springframework.web.bind.annotation.RequestHeader
import org.springframework.web.bind.annotation.CookieValue

class SessionController {

    fun fromParameter(request: HttpServletRequest, session: HttpSession) {
        val username = request.getParameter("username")
        // ruleid: vygl.kotlin.trustbound.session-trust-boundary
        session.setAttribute("username", username)
    }

    fun fromHeader(request: HttpServletRequest, session: HttpSession) {
        val role = request.getHeader("X-Role")
        // ruleid: vygl.kotlin.trustbound.session-trust-boundary
        session.setAttribute("role", role)
    }

    fun fromQueryString(request: HttpServletRequest, session: HttpSession) {
        val q = request.getQueryString()
        // ruleid: vygl.kotlin.trustbound.session-trust-boundary
        session.putValue("lastQuery", q)
    }

    fun fromInputStream(request: HttpServletRequest, session: HttpSession) {
        val body = request.getInputStream().readBytes().decodeToString()
        // ruleid: vygl.kotlin.trustbound.session-trust-boundary
        session.setAttribute("body", body)
    }

    fun fromRequestParamAnnotation(@RequestParam tenant: String, session: HttpSession) {
        // ruleid: vygl.kotlin.trustbound.session-trust-boundary
        session.setAttribute("tenant", tenant)
    }

    fun fromPathVariable(@PathVariable id: String, session: HttpSession) {
        // ruleid: vygl.kotlin.trustbound.session-trust-boundary
        session.setAttribute("id", id)
    }

    fun fromRequestHeaderAnnotation(@RequestHeader("X-User") user: String, session: HttpSession) {
        // ruleid: vygl.kotlin.trustbound.session-trust-boundary
        session.setAttribute("user", user)
    }

    fun fromCookieValue(@CookieValue("pref") pref: String, session: HttpSession) {
        // ruleid: vygl.kotlin.trustbound.session-trust-boundary
        session.setAttribute("pref", pref)
    }

    // ok: vygl.kotlin.trustbound.session-trust-boundary
    fun validatedBeforeStore(request: HttpServletRequest, session: HttpSession) {
        val raw = request.getParameter("count")
        val count = raw.toInt()
        session.setAttribute("count", count)
    }

    // ok: vygl.kotlin.trustbound.session-trust-boundary
    fun constantValue(session: HttpSession) {
        session.setAttribute("initialized", true)
    }
}
