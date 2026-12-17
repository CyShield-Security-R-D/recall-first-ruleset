using System;

public class LdapInjectionAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.aspnetcore.ldap-injection-audit
        new DirectorySearcher(taint, call);
    }

    public void Good()
    {
        // ok: vygl.csharp.aspnetcore.ldap-injection-audit
        new DirectorySearcher("safe", call);
    }
}
