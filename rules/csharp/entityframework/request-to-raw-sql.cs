using System.Data;
using System.Data.SqlClient;
using System.Data.OleDb;
using System.Linq;
using Dapper;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;

namespace Vigil.Fixtures
{
    public class SearchController : ControllerBase
    {
        private readonly AppDbContext _db;
        private readonly IDbConnection _conn;
        private readonly SqlConnection _sqlConn;

        public IActionResult ByName(HttpRequest request)
        {
            string name = request.Query["name"];
            // ruleid: vygl.csharp.entityframework.request-to-raw-sql
            var rows = _db.Users.FromSqlRaw("SELECT * FROM Users WHERE Name = '" + name + "'").ToList();
            return Ok(rows);
        }

        public IActionResult Delete(HttpRequest request)
        {
            string id = request.Form["id"];
            // ruleid: vygl.csharp.entityframework.request-to-raw-sql
            _db.Database.ExecuteSqlRaw("DELETE FROM Users WHERE Id = " + id);
            return Ok();
        }

        public IActionResult Dapper(HttpRequest request)
        {
            string email = request.Query["email"];
            // ruleid: vygl.csharp.entityframework.request-to-raw-sql
            var rows = _conn.Query<User>("SELECT * FROM Users WHERE Email = '" + email + "'");
            return Ok(rows);
        }

        public IActionResult SqlQueryRawEfCore7(HttpRequest request)
        {
            string status = request.Query["status"];
            // ruleid: vygl.csharp.entityframework.request-to-raw-sql
            var items = _db.Database.SqlQueryRaw<Item>("SELECT * FROM Items WHERE Status=" + status);
            return Ok(items);
        }

        public IActionResult ExecuteSqlCommandLegacy(HttpRequest request)
        {
            string role = request.Headers["X-Role"];
            // ruleid: vygl.csharp.entityframework.request-to-raw-sql
            _db.Database.ExecuteSqlCommand("UPDATE Users SET Role='" + role + "' WHERE Id=1");
            return Ok();
        }

        public IActionResult SqlCommandCtor(HttpRequest request)
        {
            string name = request.Cookies["user"];
            // ruleid: vygl.csharp.entityframework.request-to-raw-sql
            var cmd = new SqlCommand("SELECT * FROM Users WHERE Name='" + name + "'", _sqlConn);
            return Ok();
        }

        public IActionResult CommandTextSink(HttpRequest request)
        {
            string name = request.RouteValues["name"]?.ToString();
            var cmd = new SqlCommand();
            // ruleid: vygl.csharp.entityframework.request-to-raw-sql
            cmd.CommandText = "SELECT * FROM Users WHERE Name='" + name + "'";
            return Ok();
        }

        public IActionResult DataAdapterSink(HttpRequest request)
        {
            string table = request.Form["table"];
            // ruleid: vygl.csharp.entityframework.request-to-raw-sql
            var da = new SqlDataAdapter("SELECT * FROM " + table, _sqlConn);
            return Ok();
        }

        public IActionResult OleDbSink(HttpRequest request)
        {
            string val = request.Query["val"];
            // ruleid: vygl.csharp.entityframework.request-to-raw-sql
            var cmd = new OleDbCommand("SELECT * FROM T WHERE V='" + val + "'");
            return Ok();
        }

        public IActionResult DapperQueryMultiple(HttpRequest request)
        {
            string id = request.Form["id"];
            // ruleid: vygl.csharp.entityframework.request-to-raw-sql
            using var multi = _conn.QueryMultiple("SELECT * FROM A WHERE Id=" + id + "; SELECT * FROM B WHERE Id=" + id);
            return Ok();
        }

        public IActionResult DapperExecuteScalar(HttpRequest request)
        {
            string name = request.Query["name"];
            // ruleid: vygl.csharp.entityframework.request-to-raw-sql
            var count = _conn.ExecuteScalar("SELECT COUNT(*) FROM Users WHERE Name='" + name + "'");
            return Ok(count);
        }

        public IActionResult LegacySystemWebSource()
        {
            string name = Request.QueryString["name"];
            // ruleid: vygl.csharp.entityframework.request-to-raw-sql
            var rows = _db.Users.FromSqlRaw("SELECT * FROM Users WHERE Name='" + name + "'").ToList();
            return Ok(rows);
        }

        public IActionResult SafeParam(HttpRequest request)
        {
            string name = request.Query["name"];
            // ok: vygl.csharp.entityframework.request-to-raw-sql
            var rows = _db.Users.FromSqlRaw("SELECT * FROM Users WHERE Name = {0}", name).ToList();
            return Ok(rows);
        }

        public IActionResult SafeValidated(HttpRequest request)
        {
            int id = int.Parse(request.Query["id"]);
            // ok: vygl.csharp.entityframework.request-to-raw-sql
            _db.Database.ExecuteSqlRaw("DELETE FROM Users WHERE Id = " + id);
            return Ok();
        }

        public IActionResult SafeGuidValidated(HttpRequest request)
        {
            var g = System.Guid.Parse(request.Query["uid"]);
            // ok: vygl.csharp.entityframework.request-to-raw-sql
            _db.Database.ExecuteSqlRaw("SELECT * FROM T WHERE uid=" + g.ToString());
            return Ok();
        }
    }
}
