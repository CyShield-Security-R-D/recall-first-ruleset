using System.Threading.Tasks;
using Microsoft.EntityFrameworkCore;

namespace Vigil.Fixtures
{
    public class InventoryService
    {
        private readonly AppDbContext _db;

        public int Restock(string sku)
        {
            // ruleid: vygl.csharp.entityframework.executesqlraw-concat
            return _db.Database.ExecuteSqlRaw("UPDATE Inventory SET Qty = Qty + 1 WHERE Sku = '" + sku + "'");
        }

        public async Task<int> PurgeAsync(string region)
        {
            // ruleid: vygl.csharp.entityframework.executesqlraw-concat
            return await _db.Database.ExecuteSqlRawAsync("DELETE FROM Inventory WHERE Region = " + region);
        }

        public int RestockSafe(string sku)
        {
            // ok: vygl.csharp.entityframework.executesqlraw-concat
            return _db.Database.ExecuteSqlRaw("UPDATE Inventory SET Qty = Qty + 1 WHERE Sku = {0}", sku);
        }

        public int ConstantSplit()
        {
            // ok: vygl.csharp.entityframework.executesqlraw-concat
            return _db.Database.ExecuteSqlRaw("UPDATE Inventory " + "SET Qty = 0");
        }
    }
}
