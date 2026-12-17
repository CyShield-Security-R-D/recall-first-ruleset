using Microsoft.AspNetCore.Mvc;

namespace Courier.Web
{
    public class AddressBookController : Controller
    {
        private readonly IAddressBook _book;

        public AddressBookController(IAddressBook book) { _book = book; }

        // ruleid: vygl.csharp.csrf.csrf
        [HttpPost]
        public IActionResult AddEntry(string street, string city)
        {
            _book.Insert(street, city);
            return RedirectToAction("List");
        }

        // ruleid: vygl.csharp.csrf.csrf
        [HttpDelete]
        public IActionResult RemoveEntry(int entryId)
        {
            _book.Drop(entryId);
            return NoContent();
        }

        // ruleid: vygl.csharp.csrf.csrf
        [HttpPut]
        public IActionResult ReplaceEntry(int entryId, string street)
        {
            _book.Overwrite(entryId, street);
            return Ok();
        }

        // ok: vygl.csharp.csrf.csrf
        [HttpPatch]
        [ValidateAntiForgeryToken]
        public IActionResult RenameEntry(int entryId, string label)
        {
            _book.Relabel(entryId, label);
            return Ok();
        }

        // Read-only action: no state change, no token needed.
        // ok: vygl.csharp.csrf.csrf
        [HttpGet]
        public IActionResult List()
        {
            return View(_book.All());
        }
    }

    [AutoValidateAntiforgeryToken]
    public class DepotController : Controller
    {
        private readonly IDepotRegistry _depots = new SqlDepotRegistry();

        // ok: vygl.csharp.csrf.csrf
        [HttpPost]
        public IActionResult CloseDepot(int depotId)
        {
            _depots.Close(depotId);
            return Ok();
        }
    }

    [ValidateAntiForgeryToken]
    public class FleetController : Controller
    {
        private readonly IFleetLedger _fleet = new FleetLedger();

        // ok: vygl.csharp.csrf.csrf
        [HttpDelete]
        public IActionResult RetireVan(string plate)
        {
            _fleet.Retire(plate);
            return Ok();
        }
    }
}
