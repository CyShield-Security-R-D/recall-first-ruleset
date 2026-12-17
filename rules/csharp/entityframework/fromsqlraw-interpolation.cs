using System.Linq;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;

namespace Vigil.Fixtures
{
    public class ProductRepository
    {
        private readonly AppDbContext _db;

        public IQueryable<Product> ByCategory(string category)
        {
            // ruleid: vygl.csharp.entityframework.fromsqlraw-interpolation
            return _db.Products.FromSqlRaw($"SELECT * FROM Products WHERE Category = '{category}'");
        }

        public IQueryable<Product> ByName(string name)
        {
            // ruleid: vygl.csharp.entityframework.fromsqlraw-interpolation
            return _db.Products.FromSqlRaw($"SELECT * FROM Products WHERE Name = '{name}'");
        }

        public IQueryable<Product> SafeInterpolated(string category)
        {
            // ok: vygl.csharp.entityframework.fromsqlraw-interpolation
            return _db.Products.FromSqlInterpolated($"SELECT * FROM Products WHERE Category = {category}");
        }

        public IQueryable<Product> SafePositional(string category)
        {
            // ok: vygl.csharp.entityframework.fromsqlraw-interpolation
            return _db.Products.FromSqlRaw("SELECT * FROM Products WHERE Category = {0}", category);
        }
    }
}
