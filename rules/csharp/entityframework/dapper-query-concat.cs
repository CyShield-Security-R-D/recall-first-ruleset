using System.Collections.Generic;
using System.Data;
using System.Linq;
using Dapper;

namespace Vigil.Fixtures
{
    public class CustomerDao
    {
        private readonly IDbConnection _conn;

        public IEnumerable<Customer> Search(string term)
        {
            // ruleid: vygl.csharp.entityframework.dapper-query-concat
            return _conn.Query<Customer>("SELECT * FROM Customers WHERE Name LIKE '%" + term + "%'");
        }

        public Customer GetByEmail(string email)
        {
            // ruleid: vygl.csharp.entityframework.dapper-query-concat
            return _conn.QueryFirstOrDefault<Customer>("SELECT * FROM Customers WHERE Email = '" + email + "'");
        }

        public IEnumerable<Customer> SearchSafe(string term)
        {
            // ok: vygl.csharp.entityframework.dapper-query-concat
            return _conn.Query<Customer>("SELECT * FROM Customers WHERE Name LIKE @term", new { term = "%" + term + "%" });
        }

        public IEnumerable<Customer> ConstantSplit()
        {
            // ok: vygl.csharp.entityframework.dapper-query-concat
            return _conn.Query<Customer>("SELECT * FROM Customers " + "ORDER BY Name");
        }
    }
}
