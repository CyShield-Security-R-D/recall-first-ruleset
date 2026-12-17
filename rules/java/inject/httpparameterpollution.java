package travel.search;

import java.nio.charset.StandardCharsets;
import javax.servlet.http.HttpServletRequest;

public class FareSearchProxy {

    private static final String FARES = "https://fares.internal.example/api/quote";

    Object quoteByRoute(HttpServletRequest search) {
        String route = search.getParameter("route");
        // ruleid: vygl.java.inject.httpparameterpollution
        return new org.apache.http.client.methods.HttpGet(FARES + "?currency=EUR&route=" + route);
    }

    Object quoteLegacy(HttpServletRequest search) {
        String cabin = search.getParameter("cabin");
        // ruleid: vygl.java.inject.httpparameterpollution
        org.apache.commons.httpclient.methods.GetMethod legacy = new org.apache.commons.httpclient.methods.GetMethod(FARES + "?cabin=" + cabin);
        return legacy;
    }

    void quoteLegacyQuery(HttpServletRequest search, org.apache.commons.httpclient.methods.GetMethod legacy) {
        // ruleid: vygl.java.inject.httpparameterpollution
        legacy.setQueryString("pax=1&date=" + search.getParameter("date"));
    }

    Object quoteEncoded(HttpServletRequest search) {
        String route = java.net.URLEncoder.encode(search.getParameter("route"), StandardCharsets.UTF_8);
        // ok: vygl.java.inject.httpparameterpollution
        return new org.apache.http.client.methods.HttpGet(FARES + "?currency=EUR&route=" + route);
    }

    Object quoteDefault() {
        // ok: vygl.java.inject.httpparameterpollution
        return new org.apache.http.client.methods.HttpGet(FARES + "?currency=EUR&route=AMS-LIS");
    }

    Object quoteFromSession(HttpServletRequest search) {
        Object homeAirport = search.getSession().getAttribute("homeAirport");
        // ok: vygl.java.inject.httpparameterpollution
        return new org.apache.http.client.methods.HttpGet(FARES + "?from=" + homeAirport);
    }
}
