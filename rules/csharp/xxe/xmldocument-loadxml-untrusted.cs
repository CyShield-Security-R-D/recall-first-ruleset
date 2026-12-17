using System.Xml;
using Microsoft.AspNetCore.Http;

namespace Vigil.Fixtures.Xxe
{
    public class XmlDocumentLoad
    {
        public XmlDocument LoadFromForm(HttpRequest request)
        {
            var xml = request.Form["payload"];
            var doc = new XmlDocument();
            // ruleid: vygl.csharp.xxe.xmldocument-loadxml-untrusted
            doc.LoadXml(xml);
            return doc;
        }

        public XmlDocument LoadFromBody(HttpRequest request)
        {
            var body = request.Body;
            var doc = new XmlDocument();
            // ruleid: vygl.csharp.xxe.xmldocument-loadxml-untrusted
            doc.Load(body);
            return doc;
        }

        public XmlDocument LoadSafe(HttpRequest request)
        {
            var xml = request.Form["payload"];
            var doc = new XmlDocument();
            doc.XmlResolver = null;
            // ok: vygl.csharp.xxe.xmldocument-loadxml-untrusted
            doc.LoadXml(xml);
            return doc;
        }

        // narrowing check: a `.Form[...]`-shaped member on a NON-request object, in a plain
        // method (no HttpRequest/HttpContext param, class is not a Controller), must NOT
        // fire once the source is anchored — the sink still matches.
        public XmlDocument LoadFromEnvelope(MessageEnvelope envelope)
        {
            var xml = envelope.Form["payload"];
            var doc = new XmlDocument();
            // ok: vygl.csharp.xxe.xmldocument-loadxml-untrusted
            doc.LoadXml(xml);
            return doc;
        }
    }

    public class MessageEnvelope
    {
        public System.Collections.Generic.Dictionary<string, string> Form { get; set; }
    }
}
