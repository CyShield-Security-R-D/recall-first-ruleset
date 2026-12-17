using System;

public class XpathdocumentUntrustedAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.xxe.xpathdocument-untrusted-audit
        new XPathDocument(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.xxe.xpathdocument-untrusted-audit
        new XPathDocument("safe");
    }
}
