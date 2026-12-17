using System.IO;
using System.Xml;

namespace Vigil.Fixtures.Xxe
{
    public class ProhibitDtdUsage
    {
        public void ReadInline(Stream stream)
        {
            // ruleid: vygl.csharp.xxe.xmlreadersettings-prohibitdtd-false
            var settings = new XmlReaderSettings { ProhibitDtd = false };
            using var reader = XmlReader.Create(stream, settings);
            while (reader.Read()) { }
        }

        public void ReadAssigned(Stream stream)
        {
            var settings = new XmlReaderSettings();
            // ruleid: vygl.csharp.xxe.xmlreadersettings-prohibitdtd-false
            settings.ProhibitDtd = false;
            using var reader = XmlReader.Create(stream, settings);
            while (reader.Read()) { }
        }

        public void ReaderProhibit(Stream stream)
        {
            var reader = new XmlTextReader(stream);
            // ruleid: vygl.csharp.xxe.xmlreadersettings-prohibitdtd-false
            reader.ProhibitDtd = false;
            while (reader.Read()) { }
        }

        public void ReadSafe(Stream stream)
        {
            // ok: vygl.csharp.xxe.xmlreadersettings-prohibitdtd-false
            var settings = new XmlReaderSettings { DtdProcessing = DtdProcessing.Prohibit, XmlResolver = null };
            using var reader = XmlReader.Create(stream, settings);
            while (reader.Read()) { }
        }
    }
}
