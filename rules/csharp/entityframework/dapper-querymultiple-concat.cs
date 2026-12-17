using System.Data;
using System.Threading.Tasks;
using Dapper;

namespace Vigil.Fixtures
{
    public class DashboardDao
    {
        private readonly IDbConnection _conn;

        public void Load(string tenant)
        {
            // ruleid: vygl.csharp.entityframework.dapper-querymultiple-concat
            var grid = _conn.QueryMultiple("SELECT * FROM A WHERE T='" + tenant + "'; SELECT * FROM B WHERE T='" + tenant + "'");
            grid.Dispose();
        }

        public async Task LoadAsync(string tenant)
        {
            // ruleid: vygl.csharp.entityframework.dapper-querymultiple-concat
            var grid = await _conn.QueryMultipleAsync($"SELECT * FROM A WHERE T='{tenant}'; SELECT * FROM B");
            grid.Dispose();
        }

        public void LoadSafe(string tenant)
        {
            // ok: vygl.csharp.entityframework.dapper-querymultiple-concat
            var grid = _conn.QueryMultiple("SELECT * FROM A WHERE T=@t; SELECT * FROM B WHERE T=@t", new { t = tenant });
            grid.Dispose();
        }

        public void LoadConstantSplit()
        {
            // ok: vygl.csharp.entityframework.dapper-querymultiple-concat
            var grid = _conn.QueryMultiple("SELECT * FROM A; " + "SELECT * FROM B");
            grid.Dispose();
        }
    }
}
