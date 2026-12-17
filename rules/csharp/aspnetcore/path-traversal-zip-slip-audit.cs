using System;

public class PathTraversalZipSlipAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.aspnetcore.path-traversal-zip-slip-audit
        entry.ExtractToFile(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.aspnetcore.path-traversal-zip-slip-audit
        entry.ExtractToFile("safe");
    }
}
