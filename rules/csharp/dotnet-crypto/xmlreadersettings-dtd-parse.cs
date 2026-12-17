using System.IO;
using System.Xml;

namespace Vigil.Fixtures.DotnetCrypto
{
    public class XmlReaderSettingsUsage
    {
        public XmlReader CreateUnsafe(Stream stream)
        {
            var settings = new XmlReaderSettings();
            // ruleid: vygl.csharp.dotnet-crypto.xmlreadersettings-dtd-parse
            settings.DtdProcessing = DtdProcessing.Parse;
            return XmlReader.Create(stream, settings);
        }

        public XmlReader CreateUnsafeInline(Stream stream)
        {
            // ruleid: vygl.csharp.dotnet-crypto.xmlreadersettings-dtd-parse
            var settings = new XmlReaderSettings { DtdProcessing = DtdProcessing.Parse };
            return XmlReader.Create(stream, settings);
        }

        public XmlReader CreateSafe(Stream stream)
        {
            // ok: vygl.csharp.dotnet-crypto.xmlreadersettings-dtd-parse
            var settings = new XmlReaderSettings { DtdProcessing = DtdProcessing.Prohibit, XmlResolver = null };
            return XmlReader.Create(stream, settings);
        }
    }
}
