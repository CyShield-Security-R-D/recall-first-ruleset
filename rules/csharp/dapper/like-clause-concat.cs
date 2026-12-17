using System.Data;
using Dapper;

namespace Vigil.Fixtures
{
    public class CustomerSearchDao
    {
        private readonly IDbConnection _conn;

        public object ByNameLike(string term)
        {
            // ruleid: vygl.csharp.dapper.like-clause-concat
            return _conn.Query<object>("SELECT * FROM Customers WHERE Name LIKE '%" + term + "%'");
        }

        public object ByEmailLike(string term)
        {
            // ruleid: vygl.csharp.dapper.like-clause-concat
            return _conn.Query<object>("SELECT * FROM Customers WHERE Email LIKE '" + term + "%'");
        }

        public object SafeParam(string term)
        {
            string pattern = "%" + term.Replace("%", "[%]") + "%";
            // ok: vygl.csharp.dapper.like-clause-concat
            return _conn.Query<object>("SELECT * FROM Customers WHERE Name LIKE @pattern", new { pattern });
        }

        public object SafeEquals(string name)
        {
            // ok: vygl.csharp.dapper.like-clause-concat
            return _conn.Query<object>("SELECT * FROM Customers WHERE Name = @name", new { name });
        }
    }
}
