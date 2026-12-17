using ServiceStack.OrmLite;
using Microsoft.AspNetCore.Mvc;
using System.Data;

namespace Vigil.Fixtures
{
    public class ProductController : ControllerBase
    {
        private readonly IDbConnection _db;

        public IActionResult SearchByName(HttpRequest request)
        {
            string name = request.Query["name"];
            // ruleid: vygl.csharp.injection.servicestack-ormlite-taint
            var rows = _db.SqlList<Product>("SELECT * FROM Product WHERE Name='" + name + "'");
            return Ok(rows);
        }

        public IActionResult Count(HttpRequest request)
        {
            string status = request.Form["status"];
            // ruleid: vygl.csharp.injection.servicestack-ormlite-taint
            var count = _db.SqlScalar<int>("SELECT COUNT(*) FROM Product WHERE Status='" + status + "'");
            return Ok(count);
        }

        public IActionResult ExecuteSqlVuln(HttpRequest request)
        {
            string id = request.RouteValues["id"]?.ToString();
            // ruleid: vygl.csharp.injection.servicestack-ormlite-taint
            _db.ExecuteSql("DELETE FROM Product WHERE Id=" + id);
            return Ok();
        }

        public IActionResult Interpolated(HttpRequest request)
        {
            string category = request.Headers["X-Category"];
            // ruleid: vygl.csharp.injection.servicestack-ormlite-taint
            var rows = _db.SqlList<Product>($"SELECT * FROM Product WHERE Category='{category}'");
            return Ok(rows);
        }

        public IActionResult Safe(HttpRequest request)
        {
            string name = request.Query["name"];
            // ok: vygl.csharp.injection.servicestack-ormlite-taint
            var rows = _db.SqlList<Product>("SELECT * FROM Product WHERE Name=@0", name);
            return Ok(rows);
        }
    }
}
