package intranet.pages;

import java.util.Map;

public class HandbookViewResolver {

    private static final Map<String, String> CHAPTERS =
            Map.of("leave", "handbook/leave", "travel", "handbook/travel");

    org.springframework.web.servlet.ModelAndView chapter(javax.servlet.http.HttpServletRequest visit) {
        String chapter = visit.getParameter("chapter");
        // ruleid: vygl.java.inject.filedisclosurespringframework
        return new org.springframework.web.servlet.ModelAndView(chapter);
    }

    org.springframework.web.servlet.ModelAndView appendix(javax.servlet.http.HttpServletRequest visit) {
        String appendix = "handbook/" + visit.getPathInfo();
        org.springframework.web.servlet.ModelAndView view = new org.springframework.web.servlet.ModelAndView();
        // ruleid: vygl.java.inject.filedisclosurespringframework
        view.setViewName(appendix);
        return view;
    }

    org.springframework.web.servlet.ModelAndView cover(javax.servlet.http.HttpServletRequest visit) {
        String reader = visit.getParameter("reader");
        // ok: vygl.java.inject.filedisclosurespringframework
        return new org.springframework.web.servlet.ModelAndView("handbook/cover", "reader", reader);
    }

    org.springframework.web.servlet.ModelAndView contents() {
        org.springframework.web.servlet.ModelAndView view = new org.springframework.web.servlet.ModelAndView();
        // ok: vygl.java.inject.filedisclosurespringframework
        view.setViewName("handbook/contents");
        return view;
    }

    org.springframework.web.servlet.ModelAndView mappedChapter(javax.servlet.http.HttpServletRequest visit) {
        String viewName = CHAPTERS.getOrDefault(visit.getParameter("chapter"), "handbook/contents");
        // ok: vygl.java.inject.filedisclosurespringframework
        return new org.springframework.web.servlet.ModelAndView(viewName);
    }
}
