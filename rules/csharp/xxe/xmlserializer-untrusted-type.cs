using System;
using System.IO;
using System.Reflection;
using System.Xml.Serialization;
using Microsoft.AspNetCore.Http;

namespace Vigil.Fixtures.Xxe
{
    public class XmlSerializerType
    {
        public object DeserializeDynamic(HttpRequest request, Stream xml)
        {
            var typeName = request.Query["type"];
            var t = Type.GetType(typeName);
            // ruleid: vygl.csharp.xxe.xmlserializer-untrusted-type
            var serializer = new XmlSerializer(t);
            return serializer.Deserialize(xml);
        }

        public object DeserializeFromAssembly(HttpRequest request, Stream xml)
        {
            var typeName = request.Form["clrType"];
            var t = Assembly.Load("Plugins").GetType(typeName);
            // ruleid: vygl.csharp.xxe.xmlserializer-untrusted-type
            var serializer = new XmlSerializer(t);
            return serializer.Deserialize(xml);
        }

        public object DeserializeFixed(Stream xml)
        {
            // ok: vygl.csharp.xxe.xmlserializer-untrusted-type
            var serializer = new XmlSerializer(typeof(Order));
            return serializer.Deserialize(xml);
        }

        // narrowing check: a `.Form[...]`-shaped member on a NON-request object, in a plain
        // method (no HttpRequest/HttpContext param, class is not a Controller), must NOT
        // fire once the source is anchored — the Type.GetType propagator + sink still match.
        public object DeserializeFromEnvelope(RpcEnvelope envelope, Stream xml)
        {
            var typeName = envelope.Form["clrType"];
            var t = Type.GetType(typeName);
            // ok: vygl.csharp.xxe.xmlserializer-untrusted-type
            var serializer = new XmlSerializer(t);
            return serializer.Deserialize(xml);
        }
    }

    public class RpcEnvelope
    {
        public System.Collections.Generic.Dictionary<string, string> Form { get; set; }
    }

    public class Order { }
}
