using System.Threading.Tasks;
using Microsoft.EntityFrameworkCore;

namespace Vigil.Fixtures
{
    public class UserAdminService
    {
        private readonly AppDbContext _db;

        public int Deactivate(string userId)
        {
            // ruleid: vygl.csharp.entityframework.executesqlraw-interpolation
            return _db.Database.ExecuteSqlRaw($"UPDATE Users SET Active = 0 WHERE Id = {userId}");
        }

        public async Task<int> DeleteAsync(string email)
        {
            // ruleid: vygl.csharp.entityframework.executesqlraw-interpolation
            return await _db.Database.ExecuteSqlRawAsync($"DELETE FROM Users WHERE Email = '{email}'");
        }

        public int Promote(string userId)
        {
            // ok: vygl.csharp.entityframework.executesqlraw-interpolation
            return _db.Database.ExecuteSqlRaw("UPDATE Users SET Role = 'admin' WHERE Id = {0}", userId);
        }

        public int PromoteInterpolated(string userId)
        {
            // ok: vygl.csharp.entityframework.executesqlraw-interpolation
            return _db.Database.ExecuteSqlInterpolated($"UPDATE Users SET Role = 'admin' WHERE Id = {userId}");
        }
    }
}
