using System;

public class PathtraversalAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.path.pathtraversal-audit
        System.IO.File.ReadAllBytes(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.path.pathtraversal-audit
        System.IO.File.ReadAllBytes("safe");
    }
}
