package fixtures.comments;

import java.util.regex.Pattern;

public class CommentScreening {

    private static final Pattern SCRIPT_TAG = Pattern.compile("<\\s*script", Pattern.CASE_INSENSITIVE);
    private static final Pattern HANDLER_ATTR = Pattern.compile("on\\w+\\s*=");

    // The text is checked first and rewritten afterwards, so the check says nothing about the result.
    public String screenThenStrip(String comment) {
        // ruleid: vygl.java.strings.modifyaftervalidation
        SCRIPT_TAG.matcher(comment);
        if (SCRIPT_TAG.matcher(comment).find()) {
            throw new IllegalArgumentException("script tag in comment");
        }
        comment.replaceAll("\\[removed\\]", "");
        return comment;
    }

    public String screenThenAppend(String comment, String signature) {
        // ruleid: vygl.java.strings.modifyaftervalidation
        HANDLER_ATTR.matcher(comment);
        comment.concat(signature);
        return comment;
    }

    // All rewriting happens before the pattern is consulted.
    public String stripThenScreen(String comment) {
        String cleaned = comment.replace("\u0000", "");
        // ok: vygl.java.strings.modifyaftervalidation
        SCRIPT_TAG.matcher(cleaned);
        return cleaned;
    }

    // Read-only calls after validation leave the validated value untouched.
    public int screenThenMeasure(String comment) {
        // ok: vygl.java.strings.modifyaftervalidation
        HANDLER_ATTR.matcher(comment);
        comment.trim();
        return comment.length();
    }
}
