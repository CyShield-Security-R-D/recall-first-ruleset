using System.IO;
using System.Xml;

namespace Vigil.Fixtures.Xxe
{
    public class XmlTextReaderUsage
    {
        public void ReadFromStream(Stream stream)
        {
            // ruleid: vygl.csharp.xxe.xmltextreader-insecure-default
            var reader = new XmlTextReader(stream);
            while (reader.Read()) { }
        }

        public void ReadFromString(string xml)
        {
            // ruleid: vygl.csharp.xxe.xmltextreader-insecure-default
            var reader = new XmlTextReader(new StringReader(xml));
            reader.DtdProcessing = DtdProcessing.Parse;
            while (reader.Read()) { }
        }

        public void ReadSafe(Stream stream)
        {
            // ok: vygl.csharp.xxe.xmltextreader-insecure-default
            var reader = new XmlTextReader(stream);
            reader.DtdProcessing = DtdProcessing.Prohibit;
            reader.XmlResolver = null;
            while (reader.Read()) { }
        }

        public void ReadSafeNullResolver(Stream stream)
        {
            // ok: vygl.csharp.xxe.xmltextreader-insecure-default
            var reader = new XmlTextReader(stream);
            reader.XmlResolver = null;
            while (reader.Read()) { }
        }
    }
}
