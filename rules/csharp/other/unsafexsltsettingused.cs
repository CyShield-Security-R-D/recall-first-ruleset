using System.Xml.Xsl;

namespace Orchard.Reports
{
    public class StylesheetHost
    {
        public XslCompiledTransform WithScripts(string sheetPath)
        {
            // ruleid: vygl.csharp.other.unsafexsltsettingused
            var policy = new XsltSettings() { EnableScript = true };
            var engine = new XslCompiledTransform();
            engine.Load(sheetPath, policy, null);
            return engine;
        }

        public XslCompiledTransform WithDocumentFunction(string sheetPath)
        {
            // ruleid: vygl.csharp.other.unsafexsltsettingused
            XsltSettings policy = new XsltSettings() { EnableDocumentFunction = true, EnableScript = false };
            var engine = new XslCompiledTransform();
            engine.Load(sheetPath, policy, null);
            return engine;
        }

        public XslCompiledTransform Locked(string sheetPath)
        {
            // ok: vygl.csharp.other.unsafexsltsettingused
            var policy = new XsltSettings() { EnableScript = false, EnableDocumentFunction = false };
            var engine = new XslCompiledTransform();
            engine.Load(sheetPath, policy, null);
            return engine;
        }

        public XslCompiledTransform Defaults(string sheetPath)
        {
            var policy = new XsltSettings();
            // ok: vygl.csharp.other.unsafexsltsettingused
            policy.EnableScript = false;
            var engine = new XslCompiledTransform();
            // An unrelated boolean on another object is not an XSLT setting.
            // ok: vygl.csharp.other.unsafexsltsettingused
            engine.OutputSettings.Indent = true;
            engine.Load(sheetPath, policy, null);
            return engine;
        }

        public XslCompiledTransform SwitchedOnLater(string sheetPath)
        {
            var policy = new XsltSettings();
            // ruleid: vygl.csharp.other.unsafexsltsettingused
            policy.EnableDocumentFunction = true;
            var engine = new XslCompiledTransform();
            engine.Load(sheetPath, policy, null);
            return engine;
        }
    }
}
