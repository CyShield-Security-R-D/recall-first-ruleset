package newsletter.web;

import org.apache.commons.text.*;

public class SubscriptionHandler {

    void storeCampaign(javax.servlet.http.HttpServletRequest incoming, javax.servlet.http.HttpServletResponse outgoing) {
        String campaign = incoming.getParameter("campaign");
        // ruleid: vygl.java.cookie.httpresponsesplitting
        javax.servlet.http.Cookie campaignCookie = new javax.servlet.http.Cookie("campaign", campaign);
        outgoing.addCookie(campaignCookie);
    }

    void storeReferrer(javax.servlet.http.HttpServletRequest incoming, javax.servlet.http.HttpServletResponse outgoing) {
        String referrer = incoming.getHeader("Referer");
        javax.servlet.http.Cookie origin = new javax.servlet.http.Cookie("origin", "none");
        // ruleid: vygl.java.cookie.httpresponsesplitting
        origin.setValue(referrer);
        outgoing.addCookie(origin);
    }

    void storeSegment(javax.servlet.http.HttpServletRequest incoming, javax.servlet.http.HttpServletResponse outgoing) {
        String segment = org.apache.commons.text.StringEscapeUtils.escapeJava(incoming.getPathInfo());
        // ok: vygl.java.cookie.httpresponsesplitting
        javax.servlet.http.Cookie segmentCookie = new javax.servlet.http.Cookie("segment", segment);
        outgoing.addCookie(segmentCookie);
    }

    void storeFrequency(javax.servlet.http.HttpServletResponse outgoing, int perWeek) {
        // ok: vygl.java.cookie.httpresponsesplitting
        javax.servlet.http.Cookie frequency = new javax.servlet.http.Cookie("frequency", Integer.toString(perWeek));
        outgoing.addCookie(frequency);
    }

    void storeDefault(javax.servlet.http.HttpServletRequest incoming, javax.servlet.http.HttpServletResponse outgoing) {
        String ignored = incoming.getParameter("unused");
        javax.servlet.http.Cookie digest = new javax.servlet.http.Cookie("digest", "weekly");
        // ok: vygl.java.cookie.httpresponsesplitting
        digest.setValue("monthly");
        outgoing.addCookie(digest);
    }
}
