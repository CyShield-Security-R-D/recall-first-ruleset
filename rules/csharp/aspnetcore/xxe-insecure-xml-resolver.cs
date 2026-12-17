using System.IO;
using System.Xml;

namespace Vigil.Fixtures
{
    public class XmlIngest
    {
        public XmlDocument LoadDoc(string xml)
        {
            var doc = new XmlDocument();
            // ruleid: vygl.csharp.aspnetcore.xxe-insecure-xml-resolver
            doc.XmlResolver = new XmlUrlResolver();
            doc.LoadXml(xml);
            return doc;
        }

        public void Read(Stream stream)
        {
            // ruleid: vygl.csharp.aspnetcore.xxe-insecure-xml-resolver
            var settings = new XmlReaderSettings { DtdProcessing = DtdProcessing.Parse };
            using var reader = XmlReader.Create(stream, settings);
            while (reader.Read()) { }
        }

        public XmlDocument LoadSafe(string xml)
        {
            var doc = new XmlDocument();
            // ok: vygl.csharp.aspnetcore.xxe-insecure-xml-resolver
            doc.XmlResolver = null;
            doc.LoadXml(xml);
            return doc;
        }

        public void ReadSafe(Stream stream)
        {
            // ok: vygl.csharp.aspnetcore.xxe-insecure-xml-resolver
            var settings = new XmlReaderSettings { DtdProcessing = DtdProcessing.Prohibit, XmlResolver = null };
            using var reader = XmlReader.Create(stream, settings);
            while (reader.Read()) { }
        }
    }
}
