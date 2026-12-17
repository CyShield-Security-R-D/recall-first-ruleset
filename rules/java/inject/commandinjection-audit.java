public class CommandinjectionAudit {
    public void bad(String taint) throws Exception {
        ProcessBuilder pb = null;
        // ruleid: vygl.java.inject.commandinjection-audit
        pb.command(taint);
    }

    public void good() throws Exception {
        ProcessBuilder pb = null;
        // ok: vygl.java.inject.commandinjection-audit
        pb.command("safe");
    }

    // a value that is not a parameter is outside the audit premise
    public void local() throws Exception {
        String local = System.getProperty("user.dir");
        ProcessBuilder pb = null;
        // ok: vygl.java.inject.commandinjection-audit
        pb.command(local);
    }

    // a private helper fed from a request object: the caller's parameter is not a
    // tracked type, so the helper's own parameter is the only place the value shows
    public void viaDto(java.util.Map.Entry<String, String> dto) throws Exception {
        hidden(dto.getValue());
    }

    private void hidden(String hidden) throws Exception {
        ProcessBuilder pb = null;
        // ruleid: vygl.java.inject.commandinjection-audit
        pb.command(hidden);
    }
}
