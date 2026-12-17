using System;

public class XmlserializerUntrustedTypeAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.xxe.xmlserializer-untrusted-type-audit
        new XmlSerializer(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.xxe.xmlserializer-untrusted-type-audit
        new XmlSerializer("safe");
    }
}
