using System.Xml;

namespace Vigil.Fixtures.DotnetCrypto
{
    public class XmlDocumentUsage
    {
        public XmlDocument LoadUnsafe(string xml)
        {
            var doc = new XmlDocument();
            // ruleid: vygl.csharp.dotnet-crypto.xmldocument-external-entities
            doc.XmlResolver = new XmlUrlResolver();
            doc.LoadXml(xml);
            return doc;
        }

        public XmlDocument LoadUnsafeFromFile(string path)
        {
            var doc = new XmlDocument();
            // ruleid: vygl.csharp.dotnet-crypto.xmldocument-external-entities
            doc.XmlResolver = new XmlUrlResolver();
            doc.Load(path);
            return doc;
        }

        public XmlDocument LoadSafe(string xml)
        {
            var doc = new XmlDocument();
            // ok: vygl.csharp.dotnet-crypto.xmldocument-external-entities
            doc.XmlResolver = null;
            doc.LoadXml(xml);
            return doc;
        }
    }
}
