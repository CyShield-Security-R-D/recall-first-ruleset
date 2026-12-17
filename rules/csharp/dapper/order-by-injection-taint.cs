using System.Data;
using Dapper;
using Microsoft.AspNetCore.Http;

namespace Vigil.Fixtures
{
    public class ListingDao
    {
        private readonly IDbConnection _conn;

        public object Sorted(HttpRequest request)
        {
            string sort = request.Query["sort"];
            // ruleid: vygl.csharp.dapper.order-by-injection-taint
            return _conn.Query<object>("SELECT * FROM Products ORDER BY " + sort);
        }

        public object SortedDir(HttpRequest request)
        {
            string dir = request.Query["dir"];
            // ruleid: vygl.csharp.dapper.order-by-injection-taint
            return _conn.Query<object>($"SELECT * FROM Products ORDER BY Name {dir}");
        }

        public object SortedSafe(HttpRequest request)
        {
            string sort = request.Query["sort"];
            string col = sort == "price" ? "Price" : "Name";
            // ok: vygl.csharp.dapper.order-by-injection-taint
            return _conn.Query<object>("SELECT * FROM Products ORDER BY " + col);
        }

        public object FixedSafe()
        {
            // ok: vygl.csharp.dapper.order-by-injection-taint
            return _conn.Query<object>("SELECT * FROM Products ORDER BY Name ASC");
        }
    }
}
