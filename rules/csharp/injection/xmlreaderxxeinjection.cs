using System.IO;
using System.Xml;

namespace Orchard.Feeds
{
    public class SupplierInvoiceReader
    {
        public string FirstElement(Stream invoice)
        {
            var options = new XmlReaderSettings();
            options.DtdProcessing = DtdProcessing.Parse;
            // ruleid: vygl.csharp.injection.xmlreaderxxeinjection
            var cursor = System.Xml.XmlReader.Create(invoice, options);
            cursor.MoveToContent();
            return cursor.Name;
        }

        public string FirstElementLegacy(TextReader invoiceText)
        {
            var options = new XmlReaderSettings();
            options.IgnoreComments = true;
            options.ProhibitDtd = false;
            // ruleid: vygl.csharp.injection.xmlreaderxxeinjection
            var cursor = System.Xml.XmlReader.Create(invoiceText, options);
            cursor.MoveToContent();
            return cursor.Name;
        }

        public string FirstElementNoDtd(Stream invoice)
        {
            var options = new XmlReaderSettings();
            options.DtdProcessing = DtdProcessing.Prohibit;
            // ok: vygl.csharp.injection.xmlreaderxxeinjection
            var cursor = System.Xml.XmlReader.Create(invoice, options);
            cursor.MoveToContent();
            return cursor.Name;
        }

        public string FirstElementDefaults(Stream invoice)
        {
            var options = new XmlReaderSettings();
            options.IgnoreWhitespace = true;
            // ok: vygl.csharp.injection.xmlreaderxxeinjection
            var cursor = System.Xml.XmlReader.Create(invoice, options);
            cursor.MoveToContent();
            return cursor.Name;
        }

        public string FirstElementNoSettings(string invoicePath)
        {
            // ok: vygl.csharp.injection.xmlreaderxxeinjection
            var cursor = System.Xml.XmlReader.Create(invoicePath);
            cursor.MoveToContent();
            return cursor.Name;
        }
    }
}
