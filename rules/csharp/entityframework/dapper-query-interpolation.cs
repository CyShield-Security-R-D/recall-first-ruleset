using System.Collections.Generic;
using System.Data;
using System.Threading.Tasks;
using Dapper;

namespace Vigil.Fixtures
{
    public class InvoiceDao
    {
        private readonly IDbConnection _conn;

        public IEnumerable<Invoice> ByNumber(string number)
        {
            // ruleid: vygl.csharp.entityframework.dapper-query-interpolation
            return _conn.Query<Invoice>($"SELECT * FROM Invoices WHERE Number = '{number}'");
        }

        public async Task<Invoice> ByIdAsync(string id)
        {
            // ruleid: vygl.csharp.entityframework.dapper-query-interpolation
            return await _conn.QueryFirstOrDefaultAsync<Invoice>($"SELECT * FROM Invoices WHERE Id = {id}");
        }

        public IEnumerable<Invoice> ByNumberSafe(string number)
        {
            // ok: vygl.csharp.entityframework.dapper-query-interpolation
            return _conn.Query<Invoice>("SELECT * FROM Invoices WHERE Number = @number", new { number });
        }

        public IEnumerable<Invoice> AllSafe()
        {
            // ok: vygl.csharp.entityframework.dapper-query-interpolation
            return _conn.Query<Invoice>("SELECT * FROM Invoices ORDER BY Number");
        }
    }
}
