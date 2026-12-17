package storefront.actions;

import java.util.Map;

public class ProductBannerAction {

    Object resolveField(com.opensymphony.xwork2.util.ValueStack stack, String fieldPath) {
        // ruleid: vygl.java.inject.ognlinjection
        return stack.findValue(fieldPath);
    }

    String renderBanner(com.opensymphony.xwork2.util.ValueStack stack, String bannerTemplate) {
        // ruleid: vygl.java.inject.ognlinjection
        return com.opensymphony.xwork2.util.TextParseUtil.translateVariables(bannerTemplate, stack);
    }

    void applyOverrides(com.opensymphony.xwork2.ognl.OgnlUtil ognl, Map<String, Object> overrides, Object product, Map<String, Object> ctx) {
        // ruleid: vygl.java.inject.ognlinjection
        ognl.setProperties(overrides, product, ctx);
    }

    Object resolveName(com.opensymphony.xwork2.util.ValueStack stack) {
        // ok: vygl.java.inject.ognlinjection
        return stack.findValue("product.displayName");
    }

    void storeQuantity(com.opensymphony.xwork2.util.ValueStack stack, String quantity) {
        // ok: vygl.java.inject.ognlinjection
        stack.setValue("basket.quantity", quantity);
    }

    String renderRow(com.opensymphony.xwork2.util.ValueStack stack, int row) {
        // ok: vygl.java.inject.ognlinjection
        return com.opensymphony.xwork2.util.TextParseUtil.translateVariables("${rows[" + row + "].label}", stack);
    }
}
