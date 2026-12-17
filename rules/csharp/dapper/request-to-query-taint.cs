using System.Data;
using System.Threading.Tasks;
using Dapper;
using Microsoft.AspNetCore.Http;

namespace Vigil.Fixtures
{
    public class UserQueryDao
    {
        private readonly IDbConnection _conn;

        public object Search(HttpRequest request)
        {
            string name = request.Query["name"];
            string sql = "SELECT * FROM Users WHERE Name = '" + name + "'";
            // ruleid: vygl.csharp.dapper.request-to-query-taint
            return _conn.Query<object>(sql);
        }

        public async Task<object> GetFirst(HttpRequest request)
        {
            string id = request.Form["id"];
            // ruleid: vygl.csharp.dapper.request-to-query-taint
            return await _conn.QueryFirstAsync<object>("SELECT * FROM Users WHERE Id = " + id);
        }

        public object GetSingle(HttpRequest request)
        {
            string role = request.RouteValues["role"].ToString();
            // ruleid: vygl.csharp.dapper.request-to-query-taint
            return _conn.QuerySingleOrDefault<object>($"SELECT * FROM Users WHERE Role = '{role}'");
        }

        public object SearchSafe(HttpRequest request)
        {
            string name = request.Query["name"];
            // ok: vygl.csharp.dapper.request-to-query-taint
            return _conn.Query<object>("SELECT * FROM Users WHERE Name = @name", new { name });
        }

        public object StaticSafe()
        {
            // ok: vygl.csharp.dapper.request-to-query-taint
            return _conn.Query<object>("SELECT * FROM Users WHERE Active = 1");
        }
    }
}
