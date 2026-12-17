using RepoDb;
using Microsoft.AspNetCore.Mvc;
using System.Data.SqlClient;

namespace Vigil.Fixtures
{
    public class OrderController : ControllerBase
    {
        private readonly SqlConnection _conn;

        public IActionResult Search(HttpRequest request)
        {
            string name = request.Query["name"];
            // ruleid: vygl.csharp.injection.repodb-rawquery-taint
            var rows = _conn.ExecuteQuery<Order>("SELECT * FROM Orders WHERE Name='" + name + "'");
            return Ok(rows);
        }

        public IActionResult Delete(HttpRequest request)
        {
            string id = request.Form["id"];
            // ruleid: vygl.csharp.injection.repodb-rawquery-taint
            _conn.ExecuteNonQuery("DELETE FROM Orders WHERE Id=" + id);
            return Ok();
        }

        public IActionResult Count(HttpRequest request)
        {
            string status = request.Headers["X-Status"];
            // ruleid: vygl.csharp.injection.repodb-rawquery-taint
            var count = _conn.ExecuteScalar<int>("SELECT COUNT(*) FROM Orders WHERE Status='" + status + "'");
            return Ok(count);
        }

        public IActionResult AsyncSearch(HttpRequest request)
        {
            string name = request.Query["name"];
            // ruleid: vygl.csharp.injection.repodb-rawquery-taint
            var rows = _conn.ExecuteQueryAsync<Order>("SELECT * FROM Orders WHERE Name='" + name + "'");
            return Ok(rows);
        }

        public IActionResult Safe(HttpRequest request)
        {
            string name = request.Query["name"];
            // ok: vygl.csharp.injection.repodb-rawquery-taint
            var rows = _conn.ExecuteQuery<Order>("SELECT * FROM Orders WHERE Name=@name", new { name });
            return Ok(rows);
        }
    }
}
