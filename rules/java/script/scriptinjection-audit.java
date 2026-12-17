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

    // a value that is not a parameter is outside the audit premise
    public void local() throws Exception {
        String local = System.getProperty("user.dir");
        javax.script.ScriptEngine engine = null;
        // ok: vygl.java.script.scriptinjection-audit
        engine.eval(local);
    }

    // a private helper fed from a request object: the caller's parameter is not a
    // tracked type, so the helper's own parameter is the only place the value shows
    public void viaDto(java.util.Map.Entry<String, String> dto) throws Exception {
        hidden(dto.getValue());
    }

    private void hidden(String hidden) throws Exception {
        javax.script.ScriptEngine engine = null;
        // ruleid: vygl.java.script.scriptinjection-audit
        engine.eval(hidden);
    }
}
