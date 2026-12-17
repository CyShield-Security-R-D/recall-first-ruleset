using System.Data;
using System.Threading.Tasks;
using Dapper;
using Microsoft.AspNetCore.Http;

namespace Vigil.Fixtures
{
    public class AdminExecDao
    {
        private readonly IDbConnection _conn;

        public int Delete(HttpRequest request)
        {
            string id = request.Query["id"];
            // ruleid: vygl.csharp.dapper.request-to-execute-taint
            return _conn.Execute("DELETE FROM Users WHERE Id = " + id);
        }

        public async Task<int> Promote(HttpRequest request)
        {
            string user = request.Form["user"];
            // ruleid: vygl.csharp.dapper.request-to-execute-taint
            return await _conn.ExecuteAsync($"UPDATE Users SET Admin = 1 WHERE Name = '{user}'");
        }

        public object Count(HttpRequest request)
        {
            string tbl = request.RouteValues["tbl"].ToString();
            // ruleid: vygl.csharp.dapper.request-to-execute-taint
            return _conn.ExecuteScalar<int>("SELECT COUNT(*) FROM " + tbl);
        }

        public int DeleteSafe(HttpRequest request)
        {
            string id = request.Query["id"];
            // ok: vygl.csharp.dapper.request-to-execute-taint
            return _conn.Execute("DELETE FROM Users WHERE Id = @id", new { id });
        }

        public int StaticSafe()
        {
            // ok: vygl.csharp.dapper.request-to-execute-taint
            return _conn.Execute("DELETE FROM Sessions WHERE Expired = 1");
        }
    }
}
