using System;

public class XdocumentLoadUntrustedAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.xxe.xdocument-load-untrusted-audit
        XDocument.Load(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.xxe.xdocument-load-untrusted-audit
        XDocument.Load("safe");
    }
}
