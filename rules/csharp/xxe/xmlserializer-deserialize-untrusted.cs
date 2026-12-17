using System.IO;
using System.Xml;
using System.Xml.Serialization;
using Microsoft.AspNetCore.Http;

namespace Vigil.Fixtures.Xxe
{
    public class XmlSerializerDeserialize
    {
        public Order FromBody(HttpRequest request)
        {
            var body = request.Body;
            var serializer = new XmlSerializer(typeof(Order));
            // ruleid: vygl.csharp.xxe.xmlserializer-deserialize-untrusted
            return (Order)serializer.Deserialize(body);
        }

        public Order FromForm(HttpRequest request)
        {
            var xml = request.Form["payload"];
            var serializer = new XmlSerializer(typeof(Order));
            var reader = new XmlTextReader(new StringReader(xml));
            // ruleid: vygl.csharp.xxe.xmlserializer-deserialize-untrusted
            return (Order)serializer.Deserialize(reader);
        }

        public Order FromHardenedReader(HttpRequest request)
        {
            var serializer = new XmlSerializer(typeof(Order));
            var settings = new XmlReaderSettings { DtdProcessing = DtdProcessing.Prohibit, XmlResolver = null };
            // ok: vygl.csharp.xxe.xmlserializer-deserialize-untrusted
            return (Order)serializer.Deserialize(XmlReader.Create(request.Body, settings));
        }

        // narrowing check: a `.Body`-shaped member on a NON-request object, in a plain
        // method (no HttpRequest/HttpContext param, class is not a Controller), must NOT
        // fire once the source is anchored — the sink still matches.
        public Order FromEnvelope(MessageEnvelope envelope)
        {
            var body = envelope.Body;
            var serializer = new XmlSerializer(typeof(Order));
            // ok: vygl.csharp.xxe.xmlserializer-deserialize-untrusted
            return (Order)serializer.Deserialize(body);
        }
    }

    public class MessageEnvelope
    {
        public Stream Body { get; set; }
    }

    public class Order { }
}
