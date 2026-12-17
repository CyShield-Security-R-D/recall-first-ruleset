using PetaPoco;
using Microsoft.AspNetCore.Mvc;

namespace Vigil.Fixtures
{
    public class ProductController : ControllerBase
    {
        private readonly Database _db;

        public IActionResult Search(HttpRequest request)
        {
            string name = request.Query["name"];
            // ruleid: vygl.csharp.injection.petapoco-rawquery-taint
            var rows = _db.Query<Product>("SELECT * FROM Products WHERE Name='" + name + "'");
            return Ok(rows);
        }

        public IActionResult Fetch(HttpRequest request)
        {
            string category = request.Form["category"];
            // ruleid: vygl.csharp.injection.petapoco-rawquery-taint
            var rows = _db.Fetch<Product>("WHERE Category='" + category + "'");
            return Ok(rows);
        }

        public IActionResult Delete(HttpRequest request)
        {
            string id = request.RouteValues["id"]?.ToString();
            // ruleid: vygl.csharp.injection.petapoco-rawquery-taint
            _db.Execute("DELETE FROM Products WHERE Id=" + id);
            return Ok();
        }

        public IActionResult Interpolated(HttpRequest request)
        {
            string status = request.Headers["X-Status"];
            // ruleid: vygl.csharp.injection.petapoco-rawquery-taint
            var rows = _db.Fetch<Product>($"WHERE Status='{status}'");
            return Ok(rows);
        }

        public IActionResult Safe(HttpRequest request)
        {
            string name = request.Query["name"];
            // ok: vygl.csharp.injection.petapoco-rawquery-taint
            var rows = _db.Query<Product>("SELECT * FROM Products WHERE Name=@0", name);
            return Ok(rows);
        }
    }
}
