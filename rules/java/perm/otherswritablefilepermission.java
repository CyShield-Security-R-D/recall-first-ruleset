package fixtures.exports;

import java.nio.file.attribute.PosixFilePermission;
import java.util.Set;

public class ExportFolderPreparer {

    // Every local account may drop files into the export folder.
    public void openForEveryone(java.nio.file.Path exportDir) throws Exception {
        Set<PosixFilePermission> mode = new java.util.HashSet<>();
        mode.add(PosixFilePermission.OWNER_READ);
        mode.add(PosixFilePermission.OWNER_WRITE);
        // ruleid: vygl.java.perm.otherswritablefilepermission
        mode.add(PosixFilePermission.OTHERS_WRITE);
        java.nio.file.Files.setPosixFilePermissions(exportDir, mode);
    }

    // World readable and world executable are flagged as well.
    public void publishScript(java.nio.file.Path script) throws Exception {
        Set<PosixFilePermission> mode = java.util.EnumSet.of(PosixFilePermission.OWNER_EXECUTE);
        // ruleid: vygl.java.perm.otherswritablefilepermission
        mode.add(PosixFilePermission.OTHERS_READ);
        // ruleid: vygl.java.perm.otherswritablefilepermission
        mode.add(PosixFilePermission.OTHERS_EXECUTE);
        java.nio.file.Files.setPosixFilePermissions(script, mode);
    }

    // Owner and group only.
    public void restrictToTeam(java.nio.file.Path exportDir) throws Exception {
        Set<PosixFilePermission> mode = new java.util.HashSet<>();
        // ok: vygl.java.perm.otherswritablefilepermission
        mode.add(PosixFilePermission.OWNER_WRITE);
        // ok: vygl.java.perm.otherswritablefilepermission
        mode.add(PosixFilePermission.GROUP_READ);
        java.nio.file.Files.setPosixFilePermissions(exportDir, mode);
    }

    // Taking a permission away from "others" is the opposite operation.
    public void closeDown(java.nio.file.Path exportDir) throws Exception {
        Set<PosixFilePermission> mode = java.nio.file.Files.getPosixFilePermissions(exportDir);
        // ok: vygl.java.perm.otherswritablefilepermission
        mode.remove(PosixFilePermission.OTHERS_WRITE);
        java.nio.file.Files.setPosixFilePermissions(exportDir, mode);
    }
}
