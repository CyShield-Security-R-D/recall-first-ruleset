using System.Collections.Generic;
using System.Data.Entity;
using System.Linq;

namespace Vigil.Fixtures
{
    public class ReportService
    {
        private readonly LegacyDbContext _db;

        public List<string> Names(string dept)
        {
            // ruleid: vygl.csharp.entityframework.sqlquery-concat
            return _db.Database.SqlQuery<string>("SELECT Name FROM Employees WHERE Dept = '" + dept + "'").ToList();
        }

        public List<Employee> ByTitle(string title)
        {
            // ruleid: vygl.csharp.entityframework.sqlquery-concat
            return _db.Employees.SqlQuery($"SELECT * FROM Employees WHERE Title = '{title}'").ToList();
        }

        public List<string> NamesSafe(string dept)
        {
            // ok: vygl.csharp.entityframework.sqlquery-concat
            return _db.Database.SqlQuery<string>("SELECT Name FROM Employees WHERE Dept = {0}", dept).ToList();
        }

        public List<Employee> ByTitleSafe(string title)
        {
            // ok: vygl.csharp.entityframework.sqlquery-concat
            return _db.Employees.SqlQuery("SELECT * FROM Employees WHERE Title = {0}", title).ToList();
        }
    }
}
