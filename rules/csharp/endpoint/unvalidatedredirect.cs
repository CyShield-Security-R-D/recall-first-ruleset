using System;
using Microsoft.AspNetCore.Mvc;

namespace Greenhouse.Portal
{
    public class VisitorDeskController : Controller
    {
        public IActionResult AfterCheckIn(string continueTo)
        {
            // ruleid: vygl.csharp.endpoint.unvalidatedredirect
            return Redirect(continueTo);
        }

        public IActionResult MovedTour(string campus, string tourPage)
        {
            string destination = "https://" + campus + "/tours/" + tourPage;
            // ruleid: vygl.csharp.endpoint.unvalidatedredirect
            return RedirectPermanent(destination);
        }

        public ActionResult LeaveKiosk(string exitLink)
        {
            // ruleid: vygl.csharp.endpoint.unvalidatedredirect
            return new RedirectResult(exitLink);
        }

        public IActionResult AfterCheckInChecked(string continueTo)
        {
            if (Url.IsLocalUrl(continueTo))
            {
                // ok: vygl.csharp.endpoint.unvalidatedredirect
                return Redirect(continueTo);
            }
            return RedirectToAction("Welcome");
        }

        public IActionResult BadgePage(int badgeNumber)
        {
            // Target is produced by the routing table, not taken from the caller.
            // ok: vygl.csharp.endpoint.unvalidatedredirect
            return Redirect(Url.Action("Badge", "VisitorDesk", new { id = badgeNumber }));
        }

        public IActionResult HelpCentre()
        {
            // ok: vygl.csharp.endpoint.unvalidatedredirect
            return Redirect("https://help.greenhouse.example/visitors");
        }
    }
}
