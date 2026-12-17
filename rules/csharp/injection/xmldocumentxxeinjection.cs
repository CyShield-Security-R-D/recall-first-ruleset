using System.Xml;

namespace Orchard.Feeds
{
    public class WeatherFeedParser
    {
        public string StationName(string feedPath)
        {
            var feed = new XmlDocument();
            // ruleid: vygl.csharp.injection.xmldocumentxxeinjection
            feed.Load(feedPath);
            return feed.DocumentElement.GetAttribute("station");
        }

        public int ForecastCount(string feedMarkup)
        {
            XmlDocument feed = new XmlDocument { PreserveWhitespace = true };
            // ruleid: vygl.csharp.injection.xmldocumentxxeinjection
            feed.LoadXml(feedMarkup);
            return feed.GetElementsByTagName("forecast").Count;
        }

        public string StationNameHardened(string feedPath)
        {
            var feed = new XmlDocument();
            feed.XmlResolver = null;
            // ok: vygl.csharp.injection.xmldocumentxxeinjection
            feed.Load(feedPath);
            return feed.DocumentElement.GetAttribute("station");
        }

        public int ForecastCountHardened(string feedMarkup)
        {
            var feed = new XmlDocument { XmlResolver = null };
            // ok: vygl.csharp.injection.xmldocumentxxeinjection
            feed.LoadXml(feedMarkup);
            return feed.GetElementsByTagName("forecast").Count;
        }

        public string RegionFullyQualified(string feedPath)
        {
            var regional = new System.Xml.XmlDocument();
            // Same weakness, but the engine does not tie the qualified type name to the sink today.
            // todoruleid: vygl.csharp.injection.xmldocumentxxeinjection
            regional.Load(feedPath);
            return regional.DocumentElement.GetAttribute("region");
        }

        public void SaveCopy(string target)
        {
            var blank = new XmlDocument();
            blank.AppendChild(blank.CreateElement("feeds"));
            // Writing a document out does not parse untrusted markup.
            // ok: vygl.csharp.injection.xmldocumentxxeinjection
            blank.Save(target);
        }
    }
}
