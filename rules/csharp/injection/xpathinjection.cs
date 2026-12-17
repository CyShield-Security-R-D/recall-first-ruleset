using System.Xml;
using System.Xml.Linq;
using System.Xml.Schema;
using System.Xml.XPath;

namespace Orchard.Catalogue
{
    public class VarietyCatalogue
    {
        public XmlNode FindVariety(XmlDocument catalogue, string varietyName)
        {
            // ruleid: vygl.csharp.injection.xpathinjection
            return catalogue.SelectSingleNode("/varieties/variety[@name='" + varietyName + "']");
        }

        public XmlNodeList FindByGrower(XmlNode root, string grower)
        {
            string query = string.Format("//variety[grower='{0}']", grower);
            // ruleid: vygl.csharp.injection.xpathinjection
            return root.SelectNodes(query);
        }

        public object CountRipe(XPathNavigator pointer, string month)
        {
            // ruleid: vygl.csharp.injection.xpathinjection
            return pointer.Evaluate("count(//variety[ripens='" + month + "'])");
        }

        public XElement FindInLinqTree(XElement tree, string rootstock)
        {
            // ruleid: vygl.csharp.injection.xpathinjection
            return tree.XPathSelectElement("./variety[rootstock='" + rootstock + "']");
        }

        public void ConfigureKey(XmlSchemaXPath selector, string fieldName)
        {
            // ruleid: vygl.csharp.injection.xpathinjection
            selector.XPath = ".//" + fieldName;
        }

        public XmlNodeList AllVarieties(XmlDocument catalogue)
        {
            // ok: vygl.csharp.injection.xpathinjection
            return catalogue.SelectNodes("/varieties/variety");
        }

        public XElement FirstInLinqTree(XElement tree)
        {
            // ok: vygl.csharp.injection.xpathinjection
            return tree.XPathSelectElement("./variety[1]");
        }

        public void ConfigureFixedKey(XmlSchemaXPath selector)
        {
            // A fixed selector is harmless, yet it is reported at present.
            // todook: vygl.csharp.injection.xpathinjection
            selector.XPath = ".//variety";
        }

        public XElement FindWithoutXPath(XElement tree, string rootstock)
        {
            // ok: vygl.csharp.injection.xpathinjection
            return tree.Elements("variety").FirstOrDefault(v => (string)v.Element("rootstock") == rootstock);
        }
    }
}
