package fixtures.plugins;

import java.lang.reflect.ReflectPermission;
import java.security.PermissionCollection;
import java.security.Permissions;

public class PluginSandboxPolicy extends java.security.Policy {

    @Override
    public PermissionCollection getPermissions(java.security.CodeSource origin) {
        PermissionCollection granted = new Permissions();

        // Lets plugin code define its own class loader and escape the sandbox.
        // ruleid: vygl.java.perm.dangerouspermissions
        RuntimePermission loaderGrant = new RuntimePermission("createClassLoader");
        loaderGrant.checkGuard(origin);
        granted.add(loaderGrant);

        // Lets plugin code read and write private members through reflection.
        // ruleid: vygl.java.perm.dangerouspermissions
        granted.add(new ReflectPermission("suppressAccessChecks"));

        return granted;
    }

    public PermissionCollection trustedExtensions() {
        PermissionCollection extra = new Permissions();
        // ruleid: vygl.java.perm.dangerouspermissions
        extra.add(new RuntimePermission("createClassLoader"));
        return extra;
    }

    public PermissionCollection readOnlyPlugins() {
        PermissionCollection minimal = new Permissions();
        // ok: vygl.java.perm.dangerouspermissions
        minimal.add(new RuntimePermission("getenv.PLUGIN_HOME"));
        // ok: vygl.java.perm.dangerouspermissions
        minimal.add(new java.util.PropertyPermission("plugin.locale", "read"));
        RuntimePermission stackGrant = new RuntimePermission("getStackTrace");
        // ok: vygl.java.perm.dangerouspermissions
        minimal.add(stackGrant);
        return minimal;
    }
}
