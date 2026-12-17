using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace Bookshelf.Web.Controllers
{
    // ruleid: vygl.csharp.aspnetcore.missing-authorization-on-controller
    public class PayrollController : Controller
    {
        public IActionResult Summary() => View();
    }

    // ruleid: vygl.csharp.aspnetcore.missing-authorization-on-controller
    public class WarehouseStockController : ControllerBase
    {
        public IActionResult Count(int shelf) => Ok(shelf);
    }

    // ok: vygl.csharp.aspnetcore.missing-authorization-on-controller
    [Authorize]
    public class TimesheetController : Controller
    {
        public IActionResult Mine() => View();
    }

    // ok: vygl.csharp.aspnetcore.missing-authorization-on-controller
    [Authorize(Policy = "StockClerks")]
    public class ReorderController : ControllerBase
    {
        public IActionResult Pending() => Ok();
    }

    // ok: vygl.csharp.aspnetcore.missing-authorization-on-controller
    [AllowAnonymous]
    public class StatusPageController : ControllerBase
    {
        public IActionResult Ping() => Ok("up");
    }

    // Not an MVC controller: no framework base type.
    // ok: vygl.csharp.aspnetcore.missing-authorization-on-controller
    public class ForkliftController : MachineDriver
    {
        public void Lift(int kilos) { }
    }
}
