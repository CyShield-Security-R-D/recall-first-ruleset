package fixtures.receipts;

import java.util.Formatter;
import javax.servlet.http.HttpServletRequest;

public class ReceiptPrinter {

    // The customer's note becomes part of the format template: "%n%s%s%s" style abuse.
    public void printWithNote(HttpServletRequest order, double total) {
        String note = order.getParameter("note");
        String layout = "Total: %.2f EUR -- " + note;
        // ruleid: vygl.java.strings.formatstringmanipulation
        System.out.printf(layout, total);
    }

    public void printHeader(HttpServletRequest order, Formatter out, int itemCount) {
        String shop = order.getParameter("shop");
        String layout = "Shop " + shop + " sold %d items";
        // ruleid: vygl.java.strings.formatstringmanipulation
        out.format(layout, itemCount);
    }

    public void printFooter(HttpServletRequest order, int points) {
        String layout = "Loyalty points: %d " + order.getParameter("slogan");
        // ruleid: vygl.java.strings.formatstringmanipulation
        System.out.format(layout, points);
    }

    // Request data only ever appears as an argument, never in the template.
    public void printWithNoteSafely(HttpServletRequest order, double total) {
        String note = order.getParameter("note");
        String layout = "Total: %.2f EUR -- %s";
        // ok: vygl.java.strings.formatstringmanipulation
        System.out.printf(layout, total, note);
    }

    // Template assembled from constants only.
    public void printBanner(Formatter out, int itemCount) {
        String currency = "EUR";
        String layout = "%d items, prices in " + currency;
        // ok: vygl.java.strings.formatstringmanipulation
        out.format(layout, itemCount);
    }
}
