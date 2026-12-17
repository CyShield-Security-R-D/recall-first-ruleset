using System;

public class CosmosdbRawqueryTaintAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.injection.cosmosdb-rawquery-taint-audit
        new QueryDefinition(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.injection.cosmosdb-rawquery-taint-audit
        new QueryDefinition("safe");
    }
}
