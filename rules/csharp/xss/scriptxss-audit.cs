using System;

public class ScriptxssAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.xss.scriptxss-audit
        scriptmanager.RegisterStartupScript(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.xss.scriptxss-audit
        scriptmanager.RegisterStartupScript("safe");
    }
}
