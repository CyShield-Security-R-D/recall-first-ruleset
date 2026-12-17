using System.Data;
using System.Threading.Tasks;
using Dapper;

namespace Vigil.Fixtures
{
    public class AuditDao
    {
        private readonly IDbConnection _conn;

        public int Delete(string id)
        {
            // ruleid: vygl.csharp.entityframework.dapper-execute-concat
            return _conn.Execute("DELETE FROM AuditLog WHERE Id = " + id);
        }

        public async Task<int> RedactAsync(string user)
        {
            // ruleid: vygl.csharp.entityframework.dapper-execute-concat
            return await _conn.ExecuteAsync($"UPDATE AuditLog SET Actor = 'redacted' WHERE Actor = '{user}'");
        }

        public int DeleteSafe(string id)
        {
            // ok: vygl.csharp.entityframework.dapper-execute-concat
            return _conn.Execute("DELETE FROM AuditLog WHERE Id = @id", new { id });
        }

        public int PurgeAllSafe()
        {
            // ok: vygl.csharp.entityframework.dapper-execute-concat
            return _conn.Execute("DELETE FROM AuditLog " + "WHERE CreatedAt < GETDATE()");
        }
    }
}
