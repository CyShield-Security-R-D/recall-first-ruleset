using System.Web;

namespace Lighthouse.Visitors
{
    public class TourGreetingPage : System.Web.UI.Page
    {
        public void GreetFromQuery()
        {
            string guest = Request.QueryString["guest"];
            // ruleid: vygl.csharp.xss.htmlelementxss
            Response.Write("<h2>Welcome aboard, " + guest + "</h2>");
        }

        public void RenderBadge(string badgeColour, string caption)
        {
            System.Web.UI.HtmlTextWriter canvas = new System.Web.UI.HtmlTextWriter(Response.Output);
            // ruleid: vygl.csharp.xss.htmlelementxss
            canvas.AddAttribute("style", "background:" + badgeColour);
            // ok: vygl.csharp.xss.htmlelementxss
            canvas.RenderBeginTag("span");
            // ruleid: vygl.csharp.xss.htmlelementxss
            canvas.Write(caption);
            canvas.RenderEndTag();
        }

        public void EchoCookie()
        {
            var lastTour = Request.Cookies["last-tour"];
            // ruleid: vygl.csharp.xss.htmlelementxss
            Response.Write(string.Format("<p>Your previous tour: {0}</p>", lastTour));
        }

        public void GreetEncoded()
        {
            string guest = Request.QueryString["guest"];
            // ok: vygl.csharp.xss.htmlelementxss
            Response.Write("<h2>Welcome aboard, " + HttpUtility.HtmlEncode(guest) + "</h2>");
        }

        public void RenderCleanedCaption(string caption)
        {
            System.Web.UI.HtmlTextWriter canvas = new System.Web.UI.HtmlTextWriter(Response.Output);
            var cleaner = new MarkupCleaner();
            string tidy = cleaner.Sanitize(caption);
            // ok: vygl.csharp.xss.htmlelementxss
            canvas.Write(tidy);
        }

        protected override void Render(System.Web.UI.HtmlTextWriter output)
        {
            // Constant markup, but the writer arrives as a parameter and every parameter counts as tainted.
            // todook: vygl.csharp.xss.htmlelementxss
            output.Write("<hr class=\"deck-rule\" />");
        }

        public void Footer()
        {
            // ok: vygl.csharp.xss.htmlelementxss
            Response.Write("<footer>Lamp is lit from dusk until dawn.</footer>");
        }
    }
}
