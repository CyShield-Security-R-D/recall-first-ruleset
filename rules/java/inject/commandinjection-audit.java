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
}
