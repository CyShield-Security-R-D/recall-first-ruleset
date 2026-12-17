using System.Xml.Xsl;
using Microsoft.AspNetCore.Http;

namespace Vigil.Fixtures.Xxe
{
    public class XsltUntrustedStylesheet
    {
        public XslCompiledTransform LoadFromQuery(HttpRequest request)
        {
            var path = request.Query["template"];
            var transform = new XslCompiledTransform();
            // ruleid: vygl.csharp.xxe.xslt-untrusted-stylesheet
            transform.Load(path);
            return transform;
        }

        public XslCompiledTransform LoadFromForm(HttpRequest request)
        {
            var path = request.Form["xslt"];
            var transform = new XslCompiledTransform();
            // ruleid: vygl.csharp.xxe.xslt-untrusted-stylesheet
            transform.Load(path, XsltSettings.Default, null);
            return transform;
        }

        public XslCompiledTransform LoadBundled()
        {
            var transform = new XslCompiledTransform();
            // ok: vygl.csharp.xxe.xslt-untrusted-stylesheet
            transform.Load("templates/report.xslt");
            return transform;
        }

        // narrowing check: a `.Query[...]`-shaped member on a NON-request object, in a plain
        // method (no HttpRequest/HttpContext param, class is not a Controller), must NOT
        // fire once the source is anchored — the sink still matches.
        public XslCompiledTransform LoadFromEnvelope(TemplateEnvelope envelope)
        {
            var path = envelope.Query["template"];
            var transform = new XslCompiledTransform();
            // ok: vygl.csharp.xxe.xslt-untrusted-stylesheet
            transform.Load(path);
            return transform;
        }
    }

    public class TemplateEnvelope
    {
        public System.Collections.Generic.Dictionary<string, string> Query { get; set; }
    }
}
