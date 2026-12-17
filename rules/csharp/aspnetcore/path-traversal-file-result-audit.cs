using System;

public class PathTraversalFileResultAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.aspnetcore.path-traversal-file-result-audit
        File.ReadAllText(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.aspnetcore.path-traversal-file-result-audit
        File.ReadAllText("safe");
    }
}
