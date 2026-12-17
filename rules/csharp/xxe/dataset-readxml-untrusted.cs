using System.Data;
using System.IO;
using System.Xml;
using Microsoft.AspNetCore.Http;

namespace Vigil.Fixtures.Xxe
{
    public class DataSetReadXml
    {
        public DataSet LoadBody(HttpRequest request)
        {
            var body = request.Body;
            var ds = new DataSet();
            // ruleid: vygl.csharp.xxe.dataset-readxml-untrusted
            ds.ReadXml(body);
            return ds;
        }

        public DataTable LoadForm(HttpRequest request)
        {
            var xml = request.Form["data"];
            var table = new DataTable();
            // ruleid: vygl.csharp.xxe.dataset-readxml-untrusted
            table.ReadXml(new StringReader(xml));
            return table;
        }

        public DataSet LoadHardened(HttpRequest request)
        {
            var settings = new XmlReaderSettings { DtdProcessing = DtdProcessing.Prohibit, XmlResolver = null };
            var ds = new DataSet();
            // ok: vygl.csharp.xxe.dataset-readxml-untrusted
            ds.ReadXml(XmlReader.Create(request.Body, settings));
            return ds;
        }

        // narrowing check: a `.Body`-shaped member on a NON-request object, in a plain
        // method (no HttpRequest/HttpContext param, class is not a Controller), must NOT
        // fire once the source is anchored — the sink still matches.
        public DataSet LoadFromEnvelope(MessageEnvelope envelope)
        {
            var body = envelope.Body;
            var ds = new DataSet();
            // ok: vygl.csharp.xxe.dataset-readxml-untrusted
            ds.ReadXml(body);
            return ds;
        }
    }

    public class MessageEnvelope
    {
        public Stream Body { get; set; }
    }
}
