package jacksonxml;

import com.alibaba.fastjson.JSON;
import com.alibaba.fastjson.parser.Feature;
import javax.servlet.http.HttpServletRequest;

public class FastjsonAutotype {

    public Object parse(HttpServletRequest request) {
        String body = request.getParameter("payload");
        // ruleid: vygl.java.jackson-xml.fastjson-autotype
        return JSON.parse(body);
    }

    public Object parseObject(HttpServletRequest request) {
        String body = request.getParameter("payload");
        // ruleid: vygl.java.jackson-xml.fastjson-autotype
        return JSON.parseObject(body);
    }

    public Object parseObjectClass(HttpServletRequest request) {
        String body = request.getParameter("payload");
        // ruleid: vygl.java.jackson-xml.fastjson-autotype
        return JSON.parseObject(body, Object.class);
    }

    public Object parseObjectFeature(HttpServletRequest request) {
        String body = request.getParameter("payload");
        // ruleid: vygl.java.jackson-xml.fastjson-autotype
        return JSON.parseObject(body, Object.class, Feature.SupportAutoType);
    }

    public Object parseArray(HttpServletRequest request) {
        String body = request.getParameter("payload");
        // ruleid: vygl.java.jackson-xml.fastjson-autotype
        return JSON.parseArray(body);
    }

    public Object fastjson2Parse(HttpServletRequest request) {
        String body = request.getParameter("payload");
        // ruleid: vygl.java.jackson-xml.fastjson-autotype
        return com.alibaba.fastjson2.JSON.parse(body);
    }

    public Object fastjson2ParseObject(HttpServletRequest request) {
        String body = request.getParameter("payload");
        // ruleid: vygl.java.jackson-xml.fastjson-autotype
        return com.alibaba.fastjson2.JSON.parseObject(body, Object.class);
    }

    public Object fastjson2ParseArray(HttpServletRequest request) {
        String body = request.getParameter("payload");
        // ruleid: vygl.java.jackson-xml.fastjson-autotype
        return com.alibaba.fastjson2.JSON.parseArray(body);
    }

    public Object constantString() {
        // ok: vygl.java.jackson-xml.fastjson-autotype
        return JSON.parseObject("{\"id\":1}", Object.class);
    }

    public Object constantParse() {
        // ok: vygl.java.jackson-xml.fastjson-autotype
        return JSON.parse("{\"id\":1}");
    }
}
