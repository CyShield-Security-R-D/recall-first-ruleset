package intranet.pages;

import java.util.Map;
import javax.servlet.RequestDispatcher;

public class HelpPageRouter {

    private static final Map<String, String> TOPICS =
            Map.of("vpn", "/WEB-INF/help/vpn.jsp", "badge", "/WEB-INF/help/badge.jsp");

    void showTopic(javax.servlet.http.HttpServletRequest visit, javax.servlet.http.HttpServletResponse page) throws Exception {
        String topic = visit.getParameter("topic");
        RequestDispatcher toTopic = visit.getRequestDispatcher("/WEB-INF/help/" + topic);
        // ruleid: vygl.java.inject.filedisclosurerequestdispatcher
        toTopic.forward(visit, page);
    }

    void embedFragment(javax.servlet.http.HttpServletRequest visit, javax.servlet.http.HttpServletResponse page) throws Exception {
        String fragment = visit.getHeader("X-Help-Fragment");
        RequestDispatcher toFragment = visit.getServletContext().getRequestDispatcher(fragment);
        // ruleid: vygl.java.inject.filedisclosurerequestdispatcher
        toFragment.include(visit, page);
    }

    void showIndex(javax.servlet.http.HttpServletRequest visit, javax.servlet.http.HttpServletResponse page) throws Exception {
        RequestDispatcher toIndex = visit.getRequestDispatcher("/WEB-INF/help/index.jsp");
        // ok: vygl.java.inject.filedisclosurerequestdispatcher
        toIndex.forward(visit, page);
    }

    void showMappedTopic(javax.servlet.http.HttpServletRequest visit, javax.servlet.http.HttpServletResponse page) throws Exception {
        String jsp = TOPICS.getOrDefault(visit.getParameter("topic"), "/WEB-INF/help/index.jsp");
        RequestDispatcher toTopic = visit.getRequestDispatcher(jsp);
        // ok: vygl.java.inject.filedisclosurerequestdispatcher
        toTopic.forward(visit, page);
    }
}
