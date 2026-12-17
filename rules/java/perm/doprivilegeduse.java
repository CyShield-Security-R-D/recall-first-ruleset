package fixtures.agent;

import java.security.AccessController;
import java.security.PrivilegedAction;

public class MetricsAgentLoader {

    // Reads a system property with the agent's own privileges instead of the caller's.
    public String installDirectory() {
        // ruleid: vygl.java.perm.doprivilegeduse
        return AccessController.doPrivileged(
                (PrivilegedAction<String>) () -> System.getProperty("metrics.agent.home"));
    }

    // Loading a native library inside a privileged block.
    public void loadNativeProbe() {
        // ruleid: vygl.java.perm.doprivilegeduse
        java.security.AccessController.doPrivileged(new PrivilegedAction<Void>() {
            @Override
            public Void run() {
                System.loadLibrary("metricsprobe");
                return null;
            }
        });
    }

    // Plain lookup, the caller's permissions still apply.
    public String installDirectoryUnprivileged() {
        // ok: vygl.java.perm.doprivilegeduse
        return System.getProperty("metrics.agent.home");
    }

    // Other AccessController entry points do not elevate anything.
    public void assertMayReadConfig() {
        // ok: vygl.java.perm.doprivilegeduse
        AccessController.checkPermission(new java.io.FilePermission("/etc/metrics/agent.conf", "read"));
    }

    // An unrelated helper that happens to share the method name.
    public void runLocalTask(TaskRunner localRunner) {
        // ok: vygl.java.perm.doprivilegeduse
        localRunner.doPrivileged(() -> System.gc());
    }

    interface TaskRunner { void doPrivileged(Runnable body); }
}
