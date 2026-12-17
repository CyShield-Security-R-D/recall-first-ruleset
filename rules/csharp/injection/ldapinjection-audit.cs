using System;

public class LdapinjectionAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.injection.ldapinjection-audit
        System.DirectoryServices.AccountManagement.UserPrincipal.FindByIdentity(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.injection.ldapinjection-audit
        System.DirectoryServices.AccountManagement.UserPrincipal.FindByIdentity("safe");
    }
}
