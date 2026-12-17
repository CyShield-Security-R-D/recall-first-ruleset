using System.Data;
using Dapper;

namespace Vigil.Fixtures
{
    public class MultiTenantDao
    {
        private readonly IDbConnection _conn;

        public object All(string table)
        {
            // ruleid: vygl.csharp.dapper.dynamic-identifier-injection
            return _conn.Query<object>("SELECT * FROM " + table);
        }

        public object Joined(string lookup)
        {
            // ruleid: vygl.csharp.dapper.dynamic-identifier-injection
            return _conn.Query<object>("SELECT * FROM Orders o JOIN " + lookup + " l ON o.K = l.K");
        }

        public int Wipe(string table)
        {
            // ruleid: vygl.csharp.dapper.dynamic-identifier-injection
            return _conn.Execute("UPDATE " + table + " SET Archived = 1");
        }

        public object StaticSafe()
        {
            // ok: vygl.csharp.dapper.dynamic-identifier-injection
            return _conn.Query<object>("SELECT * FROM Orders " + "WHERE Active = 1");
        }

        public object ValueSafe(string customer)
        {
            // ok: vygl.csharp.dapper.dynamic-identifier-injection
            return _conn.Query<object>("SELECT * FROM Orders WHERE Customer = @customer", new { customer });
        }
    }
}
