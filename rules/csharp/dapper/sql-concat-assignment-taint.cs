using System.Data;
using Dapper;
using Microsoft.AspNetCore.Http;

namespace Vigil.Fixtures
{
    public class FilterDao
    {
        private readonly IDbConnection _conn;

        public object Search(HttpRequest request)
        {
            string sql = "SELECT * FROM Leads WHERE 1=1";
            string name = request.Query["name"];
            if (!string.IsNullOrEmpty(name))
            {
                sql += " AND Name = '" + name + "'";
            }
            // ruleid: vygl.csharp.dapper.sql-concat-assignment-taint
            return _conn.Query<object>(sql);
        }

        public object SearchSafe(HttpRequest request)
        {
            string sql = "SELECT * FROM Leads WHERE 1=1";
            string name = request.Query["name"];
            if (!string.IsNullOrEmpty(name))
            {
                sql += " AND Name = @name";
            }
            // ok: vygl.csharp.dapper.sql-concat-assignment-taint
            return _conn.Query<object>(sql, new { name });
        }
    }
}
