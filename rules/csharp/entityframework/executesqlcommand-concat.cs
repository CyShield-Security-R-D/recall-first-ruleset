using System.Data.Entity;
using System.Threading.Tasks;

namespace Vigil.Fixtures
{
    public class LegacyAccountService
    {
        private readonly LegacyDbContext _db;

        public int Lock(string accountId)
        {
            // ruleid: vygl.csharp.entityframework.executesqlcommand-concat
            return _db.Database.ExecuteSqlCommand("UPDATE Accounts SET Locked = 1 WHERE Id = '" + accountId + "'");
        }

        public async Task<int> CloseAsync(string accountId)
        {
            // ruleid: vygl.csharp.entityframework.executesqlcommand-concat
            return await _db.Database.ExecuteSqlCommandAsync($"DELETE FROM Accounts WHERE Id = {accountId}");
        }

        public int LockSafe(string accountId)
        {
            // ok: vygl.csharp.entityframework.executesqlcommand-concat
            return _db.Database.ExecuteSqlCommand("UPDATE Accounts SET Locked = 1 WHERE Id = {0}", accountId);
        }

        public int ConstantSplit()
        {
            // ok: vygl.csharp.entityframework.executesqlcommand-concat
            return _db.Database.ExecuteSqlCommand("UPDATE Accounts " + "SET Locked = 0");
        }
    }
}
