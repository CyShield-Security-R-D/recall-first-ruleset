using SqlKata;
using SqlKata.Execution;
using Microsoft.AspNetCore.Mvc;

namespace Vigil.Fixtures
{
    public class ReportController : ControllerBase
    {
        private readonly QueryFactory _db;

        public IActionResult Search(HttpRequest request)
        {
            string status = request.Query["status"];
            var q = new Query("Orders");
            // ruleid: vygl.csharp.injection.sqlkata-rawfragment-taint
            q.WhereRaw("Status = " + status);
            return Ok(_db.Get(q));
        }

        public IActionResult SelectRaw(HttpRequest request)
        {
            string col = request.Form["col"];
            var q = new Query("Orders");
            // ruleid: vygl.csharp.injection.sqlkata-rawfragment-taint
            q.SelectRaw("SUM(" + col + ") as total");
            return Ok(_db.Get(q));
        }

        public IActionResult OrderBy(HttpRequest request)
        {
            string order = request.Query["order"];
            var q = new Query("Orders");
            // ruleid: vygl.csharp.injection.sqlkata-rawfragment-taint
            q.OrderByRaw(order);
            return Ok(_db.Get(q));
        }

        public IActionResult Interpolated(HttpRequest request)
        {
            string filter = request.Headers["X-Filter"];
            var q = new Query("Products");
            // ruleid: vygl.csharp.injection.sqlkata-rawfragment-taint
            q.WhereRaw($"Category = '{filter}'");
            return Ok(_db.Get(q));
        }

        public IActionResult Safe(HttpRequest request)
        {
            string status = request.Query["status"];
            var q = new Query("Orders");
            // ok: vygl.csharp.injection.sqlkata-rawfragment-taint
            q.Where("Status", status);
            // ok: vygl.csharp.injection.sqlkata-rawfragment-taint
            q.WhereRaw("Status = ?", new[] { status });
            return Ok(_db.Get(q));
        }
    }
}
