using System.Data.SqlClient;
using System.Data.OleDb;
using System.Data.Odbc;
using Npgsql;
using MySql.Data.MySqlClient;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using Dapper;

namespace Vigil.Fixtures
{
    public class UserController : ControllerBase
    {
        private readonly AppDbContext _db;
        private readonly SqlConnection _conn;

        public IActionResult Search(HttpRequest request)
        {
            string name = request.Query["name"];
            string query = "SELECT * FROM Users WHERE Name = '" + name + "'";

            // ruleid: vygl.csharp.aspnetcore.sql-injection-string-concat
            var cmd = new SqlCommand(query, _conn);

            // ruleid: vygl.csharp.aspnetcore.sql-injection-string-concat
            _db.Database.ExecuteSqlRaw($"DELETE FROM Users WHERE Name = '{name}'");

            return Ok();
        }

        public IActionResult RawFromSet(HttpRequest request)
        {
            string id = request.Form["id"];
            // ruleid: vygl.csharp.aspnetcore.sql-injection-string-concat
            var users = _db.Users.FromSqlRaw("SELECT * FROM Users WHERE Id = " + id).ToList();
            return Ok(users);
        }

        public IActionResult OleDbSink(HttpRequest request)
        {
            string name = request.Query["username"];
            // ruleid: vygl.csharp.aspnetcore.sql-injection-string-concat
            var cmd2 = new OleDbCommand("SELECT * FROM Users WHERE Name='" + name + "'");
            return Ok();
        }

        public IActionResult OdbcSink(HttpRequest request)
        {
            string name = request.Headers["X-User"];
            // ruleid: vygl.csharp.aspnetcore.sql-injection-string-concat
            var cmd3 = new OdbcCommand("SELECT * FROM T WHERE N=" + name);
            return Ok();
        }

        public IActionResult NpgsqlSink(HttpRequest request)
        {
            string val = request.RouteValues["id"]?.ToString();
            // ruleid: vygl.csharp.aspnetcore.sql-injection-string-concat
            var pgCmd = new NpgsqlCommand("SELECT * FROM T WHERE id=" + val);
            return Ok();
        }

        public IActionResult CommandTextAssignment(HttpRequest request)
        {
            string name = request.Cookies["session"];
            var cmd = new SqlCommand();
            // ruleid: vygl.csharp.aspnetcore.sql-injection-string-concat
            cmd.CommandText = "SELECT * FROM Orders WHERE User='" + name + "'";
            return Ok();
        }

        public IActionResult DataAdapterSink(HttpRequest request)
        {
            string table = request.Form["table"];
            // ruleid: vygl.csharp.aspnetcore.sql-injection-string-concat
            var da = new SqlDataAdapter("SELECT * FROM " + table, _conn);
            return Ok();
        }

        public IActionResult DapperSink(HttpRequest request)
        {
            string filter = request.Query["filter"];
            // ruleid: vygl.csharp.aspnetcore.sql-injection-string-concat
            var results = _conn.Query<User>("SELECT * FROM Users WHERE Name='" + filter + "'");
            return Ok(results);
        }

        public IActionResult ExecuteSqlRawAsyncSink(HttpRequest request)
        {
            string id = request.Query["id"];
            // ruleid: vygl.csharp.aspnetcore.sql-injection-string-concat
            _db.Database.ExecuteSqlRawAsync("DELETE FROM Items WHERE Id=" + id);
            return Ok();
        }

        public IActionResult EfCore6SqlQuery(HttpRequest request)
        {
            string status = request.Query["status"];
            // ruleid: vygl.csharp.aspnetcore.sql-injection-string-concat
            var items = _db.Database.SqlQuery<Item>("SELECT * FROM Items WHERE Status=" + status);
            return Ok(items);
        }

        public IActionResult MySqlSink(HttpRequest request)
        {
            string name = request.Form["name"];
            // ruleid: vygl.csharp.aspnetcore.sql-injection-string-concat
            var mysqlCmd = new MySqlCommand("SELECT * FROM Users WHERE Name='" + name + "'");
            return Ok();
        }

        public IActionResult Safe(HttpRequest request)
        {
            string name = request.Query["name"];

            // ok: vygl.csharp.aspnetcore.sql-injection-string-concat
            var cmd = new SqlCommand("SELECT * FROM Users WHERE Name = @name", _conn);
            cmd.Parameters.AddWithValue("@name", name);
            cmd.ExecuteNonQuery();

            // ok: vygl.csharp.aspnetcore.sql-injection-string-concat
            _db.Database.ExecuteSqlRaw("UPDATE Users SET Active = 1 WHERE Name = {0}", name);

            // ok: vygl.csharp.aspnetcore.sql-injection-string-concat
            var safeResults = _conn.Query<User>("SELECT * FROM Users WHERE Name=@name", new { name });

            return Ok();
        }
    }
}
