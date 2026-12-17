using LinqToDB.Data;
using Microsoft.AspNetCore.Mvc;

namespace Vigil.Fixtures
{
    public class ItemController : ControllerBase
    {
        private readonly DataConnection _db;

        public IActionResult Search(HttpRequest request)
        {
            string name = request.Query["name"];
            // ruleid: vygl.csharp.injection.linq2db-rawquery-taint
            var rows = _db.Query<Item>("SELECT * FROM Items WHERE Name='" + name + "'");
            return Ok(rows);
        }

        public IActionResult Execute(HttpRequest request)
        {
            string id = request.Form["id"];
            // ruleid: vygl.csharp.injection.linq2db-rawquery-taint
            _db.Execute("DELETE FROM Items WHERE Id=" + id);
            return Ok();
        }

        public IActionResult Interpolated(HttpRequest request)
        {
            string status = request.Headers["X-Status"];
            // ruleid: vygl.csharp.injection.linq2db-rawquery-taint
            var rows = _db.Query<Item>($"SELECT * FROM Items WHERE Status={status}");
            return Ok(rows);
        }

        public IActionResult Safe(HttpRequest request)
        {
            string name = request.Query["name"];
            // ok: vygl.csharp.injection.linq2db-rawquery-taint
            var rows = _db.Query<Item>("SELECT * FROM Items WHERE Name=@name", new DataParameter("name", name));
            return Ok(rows);
        }
    }
}
