using System.Data.SqlClient;
using System.Data.OleDb;
using System.Data.Odbc;
using Npgsql;
using MySql.Data.MySqlClient;
using Microsoft.AspNetCore.Mvc;

namespace Vigil.Fixtures
{
    public class ReportController : ControllerBase
    {
        private readonly SqlConnection _conn;

        public IActionResult FillReport(HttpRequest request)
        {
            string table = request.Query["table"];
            // ruleid: vygl.csharp.aspnetcore.sqldataadapter-taint
            var da = new SqlDataAdapter("SELECT * FROM " + table, _conn);
            var ds = new DataSet();
            da.Fill(ds);
            return Ok(ds);
        }

        public IActionResult NpgsqlAdapter(HttpRequest request)
        {
            string filter = request.Form["filter"];
            // ruleid: vygl.csharp.aspnetcore.sqldataadapter-taint
            var da = new NpgsqlDataAdapter("SELECT * FROM T WHERE F='" + filter + "'", pgConn);
            return Ok();
        }

        public IActionResult MySqlAdapter(HttpRequest request)
        {
            string name = request.Headers["X-Name"];
            // ruleid: vygl.csharp.aspnetcore.sqldataadapter-taint
            var da = new MySqlDataAdapter($"SELECT * FROM T WHERE Name='{name}'", myConn);
            return Ok();
        }

        public IActionResult OleDbAdapter(HttpRequest request)
        {
            string id = request.RouteValues["id"]?.ToString();
            // ruleid: vygl.csharp.aspnetcore.sqldataadapter-taint
            var da = new OleDbDataAdapter("SELECT * FROM T WHERE Id=" + id, oleConn);
            return Ok();
        }

        public IActionResult OdbcAdapter(HttpRequest request)
        {
            string status = request.Cookies["status"];
            // ruleid: vygl.csharp.aspnetcore.sqldataadapter-taint
            var da = new OdbcDataAdapter("SELECT * FROM T WHERE Status='" + status + "'", odbcConn);
            return Ok();
        }

        public IActionResult Safe(HttpRequest request)
        {
            string name = request.Query["name"];
            var cmd = new SqlCommand("SELECT * FROM Users WHERE Name=@name", _conn);
            cmd.Parameters.AddWithValue("@name", name);
            // ok: vygl.csharp.aspnetcore.sqldataadapter-taint
            var da = new SqlDataAdapter(cmd);
            return Ok();
        }
    }
}
