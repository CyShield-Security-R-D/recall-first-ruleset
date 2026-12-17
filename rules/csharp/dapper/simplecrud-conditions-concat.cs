using System.Data;
using System.Threading.Tasks;
using Dapper;

namespace Vigil.Fixtures
{
    public class ContactRepository
    {
        private readonly IDbConnection _conn;

        public object Find(string name)
        {
            // ruleid: vygl.csharp.dapper.simplecrud-conditions-concat
            return _conn.GetList<object>("where Name = '" + name + "'");
        }

        public async Task<object> FindAsync(string city)
        {
            // ruleid: vygl.csharp.dapper.simplecrud-conditions-concat
            return await _conn.GetListAsync<object>($"where City = '{city}'");
        }

        public int Count(string status)
        {
            // ruleid: vygl.csharp.dapper.simplecrud-conditions-concat
            return _conn.RecordCount<object>("where Status = " + status);
        }

        public object FindSafe(string name)
        {
            // ok: vygl.csharp.dapper.simplecrud-conditions-concat
            return _conn.GetList<object>("where Name = @Name", new { Name = name });
        }

        public object FindStaticSafe()
        {
            // ok: vygl.csharp.dapper.simplecrud-conditions-concat
            return _conn.GetList<object>("where Active = 1");
        }
    }
}
