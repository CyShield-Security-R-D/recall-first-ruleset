using System.Data;
using System.Text;
using Dapper;
using Microsoft.AspNetCore.Http;

namespace Vigil.Fixtures
{
    public class SearchDao
    {
        private readonly IDbConnection _conn;

        public object Filter(HttpRequest request)
        {
            string status = request.Query["status"];
            var sb = new StringBuilder("SELECT * FROM Tickets WHERE 1=1");
            sb.Append(" AND Status = '" + status + "'");
            // ruleid: vygl.csharp.dapper.sql-stringbuilder-taint
            return _conn.Query<object>(sb.ToString());
        }

        public object Filter2(HttpRequest request)
        {
            string owner = request.Form["owner"];
            var sb = new StringBuilder("SELECT * FROM Tickets WHERE 1=1");
            sb.AppendLine(" AND Owner = '" + owner + "'");
            // ruleid: vygl.csharp.dapper.sql-stringbuilder-taint
            return _conn.QueryAsync<object>(sb.ToString());
        }

        public object FilterSafe(HttpRequest request)
        {
            string status = request.Query["status"];
            var sb = new StringBuilder("SELECT * FROM Tickets WHERE 1=1");
            sb.Append(" AND Status = @status");
            // ok: vygl.csharp.dapper.sql-stringbuilder-taint
            return _conn.Query<object>(sb.ToString(), new { status });
        }
    }
}
