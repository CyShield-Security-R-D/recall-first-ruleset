using System.Data;
using System.Threading.Tasks;
using Dapper;

namespace Vigil.Fixtures
{
    public class ProductDao
    {
        private readonly IDbConnection _conn;

        public object ByName(string name)
        {
            // ruleid: vygl.csharp.dapper.sql-interpolation
            return _conn.Query<object>($"SELECT * FROM Products WHERE Name = '{name}'");
        }

        public async Task<int> Restock(int id, int qty)
        {
            // ruleid: vygl.csharp.dapper.sql-interpolation
            return await _conn.ExecuteAsync($"UPDATE Products SET Stock = {qty} WHERE Id = {id}");
        }

        public object Cmd(string sku)
        {
            // ruleid: vygl.csharp.dapper.sql-interpolation
            var cmd = new CommandDefinition($"SELECT * FROM Products WHERE Sku = '{sku}'");
            return _conn.Query<object>(cmd);
        }

        public object Safe(string name)
        {
            // ok: vygl.csharp.dapper.sql-interpolation
            return _conn.Query<object>("SELECT * FROM Products WHERE Name = @name", new { name });
        }
    }
}
