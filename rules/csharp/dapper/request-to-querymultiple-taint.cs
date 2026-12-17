using System.Data;
using System.Threading.Tasks;
using Dapper;
using Microsoft.AspNetCore.Http;

namespace Vigil.Fixtures
{
    public class DashboardDao
    {
        private readonly IDbConnection _conn;

        public object Load(HttpRequest request)
        {
            string tenant = request.Query["tenant"];
            string sql = "SELECT * FROM Orders WHERE Tenant = '" + tenant + "'; SELECT COUNT(*) FROM Orders";
            // ruleid: vygl.csharp.dapper.request-to-querymultiple-taint
            return _conn.QueryMultiple(sql);
        }

        public async Task<object> LoadAsync(HttpRequest request)
        {
            string user = request.Form["user"];
            // ruleid: vygl.csharp.dapper.request-to-querymultiple-taint
            return await _conn.QueryMultipleAsync($"SELECT * FROM Cart WHERE Owner = '{user}'; SELECT * FROM Wishlist WHERE Owner = '{user}'");
        }

        public object LoadSafe(HttpRequest request)
        {
            string tenant = request.Query["tenant"];
            // ok: vygl.csharp.dapper.request-to-querymultiple-taint
            return _conn.QueryMultiple(
                "SELECT * FROM Orders WHERE Tenant = @tenant; SELECT COUNT(*) FROM Orders WHERE Tenant = @tenant",
                new { tenant });
        }
    }
}
