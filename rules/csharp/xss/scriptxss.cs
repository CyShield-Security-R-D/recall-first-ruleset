using System.Web;
using System.Web.UI;

namespace Lighthouse.Visitors
{
    public class TourBookingPage : System.Web.UI.Page
    {
        public void ConfirmBooking()
        {
            string slot = Request.QueryString["slot"];
            // ruleid: vygl.csharp.xss.scriptxss
            ClientScript.RegisterStartupScript(GetType(), "confirm", "alert('Booked for " + slot + "');", true);
        }

        public void HighlightRow(string rowId)
        {
            string snippet = "document.getElementById('" + rowId + "').className = 'picked';";
            // ruleid: vygl.csharp.xss.scriptxss
            ScriptManager.RegisterClientScriptBlock(this, GetType(), "pick", snippet, true);
        }

        public void WarnFromHeader()
        {
            var agent = Request.Headers["User-Agent"];
            // ruleid: vygl.csharp.xss.scriptxss
            Page.ClientScript.RegisterClientScriptBlock(GetType(), "ua", "console.log('" + agent + "');", true);
        }

        public void ConfirmBookingEncoded()
        {
            string slot = Request.QueryString["slot"];
            string quoted = System.Text.Encodings.Web.JavaScriptEncoder.Default.Encode(slot);
            // ok: vygl.csharp.xss.scriptxss
            ClientScript.RegisterStartupScript(GetType(), "confirm", "alert('Booked for " + quoted + "');", true);
        }

        public void HighlightRowAsJson(string rowId)
        {
            string literal = Newtonsoft.Json.JsonConvert.SerializeObject(rowId);
            // ok: vygl.csharp.xss.scriptxss
            ScriptManager.RegisterClientScriptBlock(this, GetType(), "pick", "pickRow(" + literal + ");", true);
        }

        public void ConfirmBookingLegacyEncoder()
        {
            string slot = Request.QueryString["slot"];
            string escaped = HttpUtility.JavaScriptStringEncode(slot);
            // Correct encoder for a script context, but its name is not on the sanitizer list.
            // todook: vygl.csharp.xss.scriptxss
            ClientScript.RegisterStartupScript(GetType(), "legacy", "alert('Booked for " + escaped + "');", true);
        }

        public void StartClock()
        {
            // ok: vygl.csharp.xss.scriptxss
            ClientScript.RegisterStartupScript(GetType(), "clock", "startTideClock();", true);
        }
    }
}
