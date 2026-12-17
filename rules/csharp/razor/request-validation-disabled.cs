using System.Web.Mvc;

namespace Vigil.Fixtures.Razor
{
    public class PostController : Controller
    {
        // ruleid: vygl.csharp.razor.request-validation-disabled
        [ValidateInput(false)]
        public ActionResult Create(string body)
        {
            ViewBag.Body = body;
            return View();
        }

        public ActionResult ReadUnvalidated(HttpRequest Request)
        {
            // ruleid: vygl.csharp.razor.request-validation-disabled
            var raw = Request.Unvalidated["html"];
            ViewBag.Raw = raw;
            return View();
        }

        public class CommentModel
        {
            // ruleid: vygl.csharp.razor.request-validation-disabled
            [AllowHtml]
            public string Html { get; set; }
        }

        // ok: vygl.csharp.razor.request-validation-disabled
        [HttpPost]
        public ActionResult SafeCreate(string body)
        {
            ViewBag.Body = body;
            return View();
        }
    }
}
