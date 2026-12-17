using System.Linq;
using Microsoft.EntityFrameworkCore;

namespace Vigil.Fixtures
{
    public class OrderRepository
    {
        private readonly AppDbContext _db;

        public IQueryable<Order> ByStatus(string status)
        {
            // ruleid: vygl.csharp.entityframework.fromsqlraw-concat
            return _db.Orders.FromSqlRaw("SELECT * FROM Orders WHERE Status = '" + status + "'");
        }

        public IQueryable<Order> ByCustomer(string customerId)
        {
            // ruleid: vygl.csharp.entityframework.fromsqlraw-concat
            return _db.Orders.FromSqlRaw("SELECT * FROM Orders WHERE CustomerId = " + customerId);
        }

        public IQueryable<Order> SafePositional(string status)
        {
            // ok: vygl.csharp.entityframework.fromsqlraw-concat
            return _db.Orders.FromSqlRaw("SELECT * FROM Orders WHERE Status = {0}", status);
        }

        public IQueryable<Order> SafeConstantSplit(int limit)
        {
            // ok: vygl.csharp.entityframework.fromsqlraw-concat
            return _db.Orders.FromSqlRaw("SELECT * FROM Orders " + "ORDER BY CreatedAt");
        }
    }
}
