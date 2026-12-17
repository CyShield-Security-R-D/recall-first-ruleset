using System.Data;
using System.Threading.Tasks;
using Dapper;

namespace Vigil.Fixtures
{
    public class OrderDao
    {
        private readonly IDbConnection _conn;

        public object ByCustomer(string customer)
        {
            // ruleid: vygl.csharp.dapper.sql-string-concat
            return _conn.Query<object>("SELECT * FROM Orders WHERE Customer = '" + customer + "'");
        }

        public async Task<object> FirstByStatus(string status)
        {
            // ruleid: vygl.csharp.dapper.sql-string-concat
            return await _conn.QueryFirstAsync<object>("SELECT TOP 1 * FROM Orders WHERE Status = " + status);
        }

        public int Delete(string id)
        {
            // ruleid: vygl.csharp.dapper.sql-string-concat
            return _conn.Execute("DELETE FROM Orders WHERE Id = " + id);
        }

        public object Cmd(string region)
        {
            // ruleid: vygl.csharp.dapper.sql-string-concat
            var cmd = new CommandDefinition("SELECT * FROM Orders WHERE Region = '" + region + "'");
            return _conn.Query<object>(cmd);
        }

        public object Safe(string customer)
        {
            // ok: vygl.csharp.dapper.sql-string-concat
            return _conn.Query<object>("SELECT * FROM Orders WHERE Customer = @customer", new { customer });
        }

        public object StaticConcatSafe()
        {
            // ok: vygl.csharp.dapper.sql-string-concat
            return _conn.Query<object>("SELECT * FROM Orders " + "WHERE Active = 1");
        }
    }
}
