using System;
using System.Data;
using System.Linq;
using Dapper;
using Microsoft.EntityFrameworkCore;

namespace Vigil.Fixtures
{
    public class CatalogRepository
    {
        private readonly AppDbContext _db;
        private readonly IDbConnection _conn;

        public IQueryable<Item> ByCode(string code)
        {
            // ruleid: vygl.csharp.entityframework.raw-sql-string-format
            return _db.Items.FromSqlRaw(string.Format("SELECT * FROM Items WHERE Code = '{0}'", code));
        }

        public int Touch(string code)
        {
            // ruleid: vygl.csharp.entityframework.raw-sql-string-format
            return _db.Database.ExecuteSqlRaw(string.Format("UPDATE Items SET Seen = 1 WHERE Code = '{0}'", code));
        }

        public IEnumerable<Item> Dapper(string code)
        {
            // ruleid: vygl.csharp.entityframework.raw-sql-string-format
            return _conn.Query<Item>(string.Format("SELECT * FROM Items WHERE Code = '{0}'", code));
        }

        public IQueryable<Item> SafePositional(string code)
        {
            // ok: vygl.csharp.entityframework.raw-sql-string-format
            return _db.Items.FromSqlRaw("SELECT * FROM Items WHERE Code = {0}", code);
        }

        public IEnumerable<Item> SafeDapper(string code)
        {
            // ok: vygl.csharp.entityframework.raw-sql-string-format
            return _conn.Query<Item>("SELECT * FROM Items WHERE Code = @code", new { code });
        }
    }
}
