using System;

public class PathTraversalDirectoryOpsAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.aspnetcore.path-traversal-directory-ops-audit
        System.IO.Directory.GetFiles(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.aspnetcore.path-traversal-directory-ops-audit
        System.IO.Directory.GetFiles("safe");
    }
}
