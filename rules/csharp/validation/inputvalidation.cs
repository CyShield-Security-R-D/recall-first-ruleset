using System.Web.Mvc;

namespace Lighthouse.Guestbook
{
    public class GuestbookController : Controller
    {
        // ruleid: vygl.csharp.validation.inputvalidation
        [ValidateInput(false)]
        public ActionResult PostEntry(string visitor, string remark)
        {
            _entries.Add(visitor, remark);
            return RedirectToAction("Index");
        }

        // ruleid: vygl.csharp.validation.inputvalidation
        [ValidateInput(false)]
        public JsonResult PreviewEntry(string remark)
        {
            return Json(new { html = _formatter.Render(remark) });
        }

        // ok: vygl.csharp.validation.inputvalidation
        [ValidateInput(true)]
        public ActionResult PostChecked(string visitor, string remark)
        {
            _entries.Add(visitor, remark);
            return RedirectToAction("Index");
        }

        // Request validation stays at the framework default here.
        // ok: vygl.csharp.validation.inputvalidation
        [HttpPost]
        public ActionResult PostDefault(string visitor, string remark)
        {
            _entries.Add(visitor, remark);
            return RedirectToAction("Index");
        }

        // ok: vygl.csharp.validation.inputvalidation
        public ActionResult Index()
        {
            return View(_entries.Latest(20));
        }
    }
}
