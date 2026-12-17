using Raven.Client.Documents.Session;
using Microsoft.AspNetCore.Mvc;

namespace Vigil.Fixtures
{
    public class InventoryController : ControllerBase
    {
        private readonly IDocumentSession _session;

        public IActionResult Search(HttpRequest request)
        {
            string name = request.Query["name"];
            // ruleid: vygl.csharp.injection.ravendb-rawquery-taint
            var q = _session.Advanced.RawQuery<Item>("from Items where Name = '" + name + "'");
            return Ok(q.ToList());
        }

        public IActionResult Interpolated(HttpRequest request)
        {
            string status = request.Form["status"];
            // ruleid: vygl.csharp.injection.ravendb-rawquery-taint
            var q = _session.Advanced.RawQuery<Item>($"from Items where Status = '{status}'");
            return Ok(q.ToList());
        }

        public IActionResult Safe(HttpRequest request)
        {
            string name = request.Query["name"];
            // ok: vygl.csharp.injection.ravendb-rawquery-taint
            var q = _session.Advanced.RawQuery<Item>("from Items where Name = $name")
                .AddParameter("name", name);
            return Ok(q.ToList());
        }
    }
}
