using System.Xml;

namespace Vigil.Fixtures.Xxe
{
    public class XmlDocumentResolver
    {
        public XmlDocument LoadUrl(string xml)
        {
            var doc = new XmlDocument();
            // ruleid: vygl.csharp.xxe.xmldocument-insecure-resolver
            doc.XmlResolver = new XmlUrlResolver();
            doc.LoadXml(xml);
            return doc;
        }

        public XmlDocument LoadUrlWithCreds(string xml)
        {
            var doc = new XmlDocument();
            // ruleid: vygl.csharp.xxe.xmldocument-insecure-resolver
            doc.XmlResolver = new XmlUrlResolver();
            doc.LoadXml(xml);
            return doc;
        }

        public XmlDocument LoadSafe(string xml)
        {
            var doc = new XmlDocument();
            // ok: vygl.csharp.xxe.xmldocument-insecure-resolver
            doc.XmlResolver = null;
            doc.LoadXml(xml);
            return doc;
        }
    }
}
