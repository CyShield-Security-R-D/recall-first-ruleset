using System.Xml;
using System.Xml.Xsl;

namespace Vigil.Fixtures.Xxe
{
    public class XsltScripting
    {
        public XslCompiledTransform LoadInline(string stylesheetPath)
        {
            var transform = new XslCompiledTransform();
            // ruleid: vygl.csharp.xxe.xslt-enable-script
            var settings = new XsltSettings { EnableScript = true };
            transform.Load(stylesheetPath, settings, new XmlUrlResolver());
            return transform;
        }

        public XslCompiledTransform LoadAssigned(string stylesheetPath)
        {
            var settings = new XsltSettings();
            // ruleid: vygl.csharp.xxe.xslt-enable-script
            settings.EnableScript = true;
            var transform = new XslCompiledTransform();
            transform.Load(stylesheetPath, settings, new XmlUrlResolver());
            return transform;
        }

        public XslCompiledTransform LoadTrusted(string stylesheetPath)
        {
            var transform = new XslCompiledTransform();
            // ruleid: vygl.csharp.xxe.xslt-enable-script
            transform.Load(stylesheetPath, XsltSettings.TrustedXslt, new XmlUrlResolver());
            return transform;
        }

        public XslCompiledTransform LoadCtor(string stylesheetPath)
        {
            var transform = new XslCompiledTransform();
            // ruleid: vygl.csharp.xxe.xslt-enable-script
            var settings = new XsltSettings(true, true);
            transform.Load(stylesheetPath, settings, null);
            return transform;
        }

        public XslCompiledTransform LoadSafe(string stylesheetPath)
        {
            var transform = new XslCompiledTransform();
            // ok: vygl.csharp.xxe.xslt-enable-script
            transform.Load(stylesheetPath, XsltSettings.Default, null);
            return transform;
        }
    }
}
