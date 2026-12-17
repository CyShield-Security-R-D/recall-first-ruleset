using System;

public class RequestToCommanddefinitionTaintAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.dapper.request-to-commanddefinition-taint-audit
        new CommandDefinition(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.dapper.request-to-commanddefinition-taint-audit
        new CommandDefinition("safe");
    }
}
