using System.IO;
using System.Xml;
using System.Xml.XPath;
using Microsoft.AspNetCore.Http;

namespace Vigil.Fixtures.Xxe
{
    public class XPathDocumentUsage
    {
        public XPathDocument FromBody(HttpRequest request)
        {
            var body = request.Body;
            // ruleid: vygl.csharp.xxe.xpathdocument-untrusted
            return new XPathDocument(body);
        }

        public XPathDocument FromForm(HttpRequest request)
        {
            var xml = request.Form["payload"];
            // ruleid: vygl.csharp.xxe.xpathdocument-untrusted
            return new XPathDocument(new StringReader(xml));
        }

        public XPathDocument FromHardenedReader(HttpRequest request)
        {
            var settings = new XmlReaderSettings { DtdProcessing = DtdProcessing.Prohibit, XmlResolver = null };
            // ok: vygl.csharp.xxe.xpathdocument-untrusted
            return new XPathDocument(XmlReader.Create(request.Body, settings));
        }

        public XPathDocument FromTrustedFile()
        {
            // ok: vygl.csharp.xxe.xpathdocument-untrusted
            return new XPathDocument("config/trusted.xml");
        }

        // narrowing check: a `.Body`-shaped member on a NON-request object, in a plain
        // method (no HttpRequest/HttpContext param, class is not a Controller), must NOT
        // fire once the source is anchored — the sink still matches.
        public XPathDocument FromEnvelope(MessageEnvelope envelope)
        {
            var body = envelope.Body;
            // ok: vygl.csharp.xxe.xpathdocument-untrusted
            return new XPathDocument(body);
        }
    }

    public class MessageEnvelope
    {
        public Stream Body { get; set; }
    }
}
