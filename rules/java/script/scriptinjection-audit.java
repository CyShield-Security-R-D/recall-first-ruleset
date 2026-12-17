public class ScriptinjectionAudit {
    public void bad(String taint) throws Exception {
        javax.script.ScriptEngine engine = null;
        // ruleid: vygl.java.script.scriptinjection-audit
        engine.eval(taint);
    }

    public void good() throws Exception {
        javax.script.ScriptEngine engine = null;
        // ok: vygl.java.script.scriptinjection-audit
        engine.eval("safe");
    }
}
