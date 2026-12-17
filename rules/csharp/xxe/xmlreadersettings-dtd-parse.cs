using System.IO;
using System.Xml;

namespace Vigil.Fixtures.Xxe
{
    public class XmlReaderSettingsUsage
    {
        public void ParseInline(Stream stream)
        {
            // ruleid: vygl.csharp.xxe.xmlreadersettings-dtd-parse
            var settings = new XmlReaderSettings { DtdProcessing = DtdProcessing.Parse };
            using var reader = XmlReader.Create(stream, settings);
            while (reader.Read()) { }
        }

        public void ParseAssigned(Stream stream)
        {
            var settings = new XmlReaderSettings();
            // ruleid: vygl.csharp.xxe.xmlreadersettings-dtd-parse
            settings.DtdProcessing = DtdProcessing.Parse;
            using var reader = XmlReader.Create(stream, settings);
            while (reader.Read()) { }
        }

        public void ParseResolver(Stream stream)
        {
            var settings = new XmlReaderSettings();
            // ruleid: vygl.csharp.xxe.xmlreadersettings-dtd-parse
            settings.XmlResolver = new XmlUrlResolver();
            using var reader = XmlReader.Create(stream, settings);
            while (reader.Read()) { }
        }

        public void ParseResolverInline(Stream stream)
        {
            // ruleid: vygl.csharp.xxe.xmlreadersettings-dtd-parse
            var settings = new XmlReaderSettings { XmlResolver = new XmlUrlResolver() };
            using var reader = XmlReader.Create(stream, settings);
            while (reader.Read()) { }
        }

        public void ParseSafe(Stream stream)
        {
            // ok: vygl.csharp.xxe.xmlreadersettings-dtd-parse
            var settings = new XmlReaderSettings { DtdProcessing = DtdProcessing.Prohibit, XmlResolver = null };
            using var reader = XmlReader.Create(stream, settings);
            while (reader.Read()) { }
        }

        public void ParseDtdWithNullResolver(Stream stream)
        {
            // ok: vygl.csharp.xxe.xmlreadersettings-dtd-parse
            var settings = new XmlReaderSettings { DtdProcessing = DtdProcessing.Parse, XmlResolver = null };
            using var reader = XmlReader.Create(stream, settings);
            while (reader.Read()) { }
        }
    }
}
