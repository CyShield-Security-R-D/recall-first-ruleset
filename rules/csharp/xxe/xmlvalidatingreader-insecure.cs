using System.IO;
using System.Xml;

namespace Vigil.Fixtures.Xxe
{
    public class XmlValidatingReaderUsage
    {
        public void ValidateStream(Stream stream)
        {
            var textReader = new XmlTextReader(stream);
            // ruleid: vygl.csharp.xxe.xmlvalidatingreader-insecure
            var reader = new XmlValidatingReader(textReader);
            while (reader.Read()) { }
        }

        public void ValidateString(string xml)
        {
            // ruleid: vygl.csharp.xxe.xmlvalidatingreader-insecure
            var reader = new XmlValidatingReader(xml, XmlNodeType.Document, null);
            while (reader.Read()) { }
        }

        public void ValidateSafe(Stream stream)
        {
            // ok: vygl.csharp.xxe.xmlvalidatingreader-insecure
            var settings = new XmlReaderSettings { DtdProcessing = DtdProcessing.Prohibit, XmlResolver = null };
            using var reader = XmlReader.Create(stream, settings);
            while (reader.Read()) { }
        }
    }
}
