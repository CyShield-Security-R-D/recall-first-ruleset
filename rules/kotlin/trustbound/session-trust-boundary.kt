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

    // Same accessor name on a receiver that is not a servlet request: not request data.
    fun fromParameterOtherReceiverType(request: LocalSettings, session: HttpSession) {
        val username = request.getParameter("username")
        // ok: vygl.kotlin.trustbound.session-trust-boundary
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

    // Request-scope attributes and the MVC model are per-request stores, not session state.
    fun requestScopeIsNotSession(request: HttpServletRequest, model: org.springframework.ui.Model) {
        val msg = request.getParameter("msg")
        // ok: vygl.kotlin.trustbound.session-trust-boundary
        request.setAttribute("msg", msg)
        // ok: vygl.kotlin.trustbound.session-trust-boundary
        model.addAttribute("msg", msg)
    }

    fun webSessionAttributes(request: HttpServletRequest, webSession: org.springframework.web.server.WebSession) {
        val msg = request.getParameter("msg")
        // ruleid: vygl.kotlin.trustbound.session-trust-boundary
        webSession.attributes.put("msg", msg)
    }

    // A session under an uninformative name is bound by its declared type.
    fun typedSession(request: HttpServletRequest) {
        val msg = request.getParameter("msg")
        val s: HttpSession = request.getSession(true)
        // ruleid: vygl.kotlin.trustbound.session-trust-boundary
        s.setAttribute("msg", msg)
    }

    // A session bound by its construction: no declared type, no telling name.
    fun constructedSession(request: HttpServletRequest) {
        val s = request.session
        // ruleid: vygl.kotlin.trustbound.session-trust-boundary
        s.setAttribute("role", request.getParameter("role"))
        val hs = request.getSession(false)
        // ruleid: vygl.kotlin.trustbound.session-trust-boundary
        hs.setAttribute("role", request.getParameter("role"))
    }

    // Spring WebRequest: the scope argument decides whether this is a session write.
    fun scoped(request: HttpServletRequest, web: org.springframework.web.context.request.WebRequest) {
        // ruleid: vygl.kotlin.trustbound.session-trust-boundary
        web.setAttribute("role", request.getParameter("role"), org.springframework.web.context.request.RequestAttributes.SCOPE_SESSION)
        // ok: vygl.kotlin.trustbound.session-trust-boundary
        web.setAttribute("role", request.getParameter("role"), org.springframework.web.context.request.RequestAttributes.SCOPE_REQUEST)
    }
}
