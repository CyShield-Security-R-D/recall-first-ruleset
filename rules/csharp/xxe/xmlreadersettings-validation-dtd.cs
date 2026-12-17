using System.IO;
using System.Xml;

namespace Vigil.Fixtures.Xxe
{
    public class XmlReaderValidation
    {
        public void ValidateInline(Stream stream)
        {
            // ruleid: vygl.csharp.xxe.xmlreadersettings-validation-dtd
            var settings = new XmlReaderSettings { ValidationType = ValidationType.DTD };
            using var reader = XmlReader.Create(stream, settings);
            while (reader.Read()) { }
        }

        public void ValidateAssigned(Stream stream)
        {
            var settings = new XmlReaderSettings();
            // ruleid: vygl.csharp.xxe.xmlreadersettings-validation-dtd
            settings.ValidationType = ValidationType.DTD;
            using var reader = XmlReader.Create(stream, settings);
            while (reader.Read()) { }
        }

        public void ValidateSchema(Stream stream)
        {
            // ok: vygl.csharp.xxe.xmlreadersettings-validation-dtd
            var settings = new XmlReaderSettings { ValidationType = ValidationType.Schema, XmlResolver = null };
            using var reader = XmlReader.Create(stream, settings);
            while (reader.Read()) { }
        }
    }
}
