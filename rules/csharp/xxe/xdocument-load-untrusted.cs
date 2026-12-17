using System.Xml;
using System.Xml.Linq;
using Microsoft.AspNetCore.Http;

namespace Vigil.Fixtures.Xxe
{
    public class XDocumentLoad
    {
        public XDocument LoadBody(HttpRequest request)
        {
            var body = request.Body;
            // ruleid: vygl.csharp.xxe.xdocument-load-untrusted
            return XDocument.Load(body);
        }

        public XElement LoadElement(HttpRequest request)
        {
            var stream = request.InputStream;
            // ruleid: vygl.csharp.xxe.xdocument-load-untrusted
            return XElement.Load(stream);
        }

        public XDocument ParseForm(HttpRequest request)
        {
            var xml = request.Form["payload"];
            // ruleid: vygl.csharp.xxe.xdocument-load-untrusted
            return XDocument.Parse(xml);
        }

        public XDocument LoadHardened(HttpRequest request)
        {
            var settings = new XmlReaderSettings { DtdProcessing = DtdProcessing.Prohibit, XmlResolver = null };
            // ok: vygl.csharp.xxe.xdocument-load-untrusted
            return XDocument.Load(XmlReader.Create(request.Body, settings));
        }

        // narrowing check: a `.Body`-shaped member on a NON-request object, in a plain
        // method (no HttpRequest/HttpContext param, class is not a Controller), must NOT
        // fire once the source is anchored — the sink still matches.
        public XDocument LoadFromEnvelope(MessageEnvelope envelope)
        {
            var body = envelope.Body;
            // ok: vygl.csharp.xxe.xdocument-load-untrusted
            return XDocument.Load(body);
        }
    }

    public class MessageEnvelope
    {
        public System.IO.Stream Body { get; set; }
    }
}
