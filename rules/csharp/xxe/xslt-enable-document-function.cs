using System.Xml;
using System.Xml.Xsl;

namespace Vigil.Fixtures.Xxe
{
    public class XsltDocumentFunction
    {
        public XslCompiledTransform LoadInline(string stylesheetPath)
        {
            var transform = new XslCompiledTransform();
            // ruleid: vygl.csharp.xxe.xslt-enable-document-function
            var settings = new XsltSettings { EnableDocumentFunction = true };
            transform.Load(stylesheetPath, settings, new XmlUrlResolver());
            return transform;
        }

        public XslCompiledTransform LoadAssigned(string stylesheetPath)
        {
            var settings = new XsltSettings();
            // ruleid: vygl.csharp.xxe.xslt-enable-document-function
            settings.EnableDocumentFunction = true;
            var transform = new XslCompiledTransform();
            transform.Load(stylesheetPath, settings, new XmlUrlResolver());
            return transform;
        }

        public XslCompiledTransform LoadCtor(string stylesheetPath)
        {
            var transform = new XslCompiledTransform();
            // ruleid: vygl.csharp.xxe.xslt-enable-document-function
            var settings = new XsltSettings(true, false);
            transform.Load(stylesheetPath, settings, new XmlUrlResolver());
            return transform;
        }

        public XslCompiledTransform LoadSafe(string stylesheetPath)
        {
            var settings = new XsltSettings();
            // ok: vygl.csharp.xxe.xslt-enable-document-function
            settings.EnableDocumentFunction = false;
            var transform = new XslCompiledTransform();
            transform.Load(stylesheetPath, settings, null);
            return transform;
        }
    }
}
