using System.Web;
using System.Web.UI;
using System.Web.UI.HtmlControls;
using System.Web.UI.WebControls;
using System.Text.Encodings.Web;

namespace Vigil.Fixtures.XSS
{
    public partial class WebFormPage : Page
    {
        protected Literal litComment;
        protected HtmlGenericControl divContent;

        protected void Page_Load(object sender, EventArgs e)
        {
            // Literal.Text — raw output from query string
            string comment = Request.QueryString["comment"];
            // ruleid: vygl.csharp.xss.webforms-literal-innerhtml-xss
            litComment.Text = comment;

            // HtmlGenericControl.InnerHtml — from form field
            string note = Request.Form["note"];
            // ruleid: vygl.csharp.xss.webforms-literal-innerhtml-xss
            divContent.InnerHtml = note;

            // Page.RegisterStartupScript with tainted script
            string script = Request.QueryString["cb"];
            // ruleid: vygl.csharp.xss.webforms-literal-innerhtml-xss
            Page.RegisterStartupScript("init", "<script>" + script + "</script>");

            // ClientScriptManager via cs alias
            ClientScriptManager cs = Page.ClientScript;
            string s2 = Request.Form["s2"];
            // ruleid: vygl.csharp.xss.webforms-literal-innerhtml-xss
            cs.RegisterStartupScript(this.GetType(), "s", "<script>" + s2 + "</script>");

            // ruleid: vygl.csharp.xss.webforms-literal-innerhtml-xss
            cs.RegisterClientScriptBlock(this.GetType(), "b", "<script>" + s2 + "</script>");

            // From cookies
            string theme = Request.Cookies["theme"].Value;
            // ruleid: vygl.csharp.xss.webforms-literal-innerhtml-xss
            divContent.InnerHtml = "<div class=" + theme + ">";
        }

        protected void RenderSafeInnerHtml()
        {
            string note = Request.Form["note"];
            // ok: vygl.csharp.xss.webforms-literal-innerhtml-xss
            divContent.InnerHtml = System.Net.WebUtility.HtmlEncode(note);
        }

        protected void RenderSafeLiteral()
        {
            string comment = Request.QueryString["comment"];
            // ok: vygl.csharp.xss.webforms-literal-innerhtml-xss
            litComment.Text = HtmlEncoder.Default.Encode(comment);
        }
    }

    // A plain (non-Page, non-Controller) helper. A request-shaped `.Form[...]`
    // member on an ordinary object, in a method whose parameter is NOT
    // HttpRequest/HttpContext and outside any anchored scope, must NOT be
    // treated as a taint source by the anchored rule.
    public class PlainFormRenderer
    {
        protected Literal litOut;

        public void Render(InputModel model)
        {
            string v = model.Form["x"];
            // ok: vygl.csharp.xss.webforms-literal-innerhtml-xss
            litOut.Text = v;
        }
    }

    public class InputModel
    {
        public System.Collections.Generic.IDictionary<string, string> Form { get; set; }
    }
}
