package fixtures.backup;

import java.nio.file.Files;
import java.nio.file.attribute.PosixFilePermissions;
import java.util.Set;

public class SnapshotWriter {

    // Dump readable by every account on the host.
    public void sealNightlyDump(java.nio.file.Path dump) throws Exception {
        // ruleid: vygl.java.perm.overlypermissivefilepermissioninline
        Files.setPosixFilePermissions(dump, PosixFilePermissions.fromString("rw-r--r--"));
    }

    // Mode string parsed first and applied a few statements later.
    public void sealRestoreScript(java.nio.file.Path script) throws Exception {
        // ruleid: vygl.java.perm.overlypermissivefilepermissioninline
        Set<java.nio.file.attribute.PosixFilePermission> scriptMode = PosixFilePermissions.fromString("rwxr-xrwx");
        Files.createDirectories(script.getParent());
        Files.setPosixFilePermissions(script, scriptMode);
    }

    // Nothing granted outside owner and group.
    public void sealKeyFile(java.nio.file.Path keyFile) throws Exception {
        // ok: vygl.java.perm.overlypermissivefilepermissioninline
        Files.setPosixFilePermissions(keyFile, PosixFilePermissions.fromString("rw-------"));
    }

    public void sealTeamManifest(java.nio.file.Path manifest) throws Exception {
        // ok: vygl.java.perm.overlypermissivefilepermissioninline
        Set<java.nio.file.attribute.PosixFilePermission> manifestMode = PosixFilePermissions.fromString("rw-r-----");
        Files.setPosixFilePermissions(manifest, manifestMode);
    }

    // Mode comes from configuration, not from an inline literal.
    public void sealWithConfigured(java.nio.file.Path target, String configuredMode) throws Exception {
        // ok: vygl.java.perm.overlypermissivefilepermissioninline
        Files.setPosixFilePermissions(target, PosixFilePermissions.fromString(configuredMode));
    }
}
