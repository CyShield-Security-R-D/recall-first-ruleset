using System;
using System.Data;
using Dapper;

namespace Vigil.Fixtures
{
    public class InvoiceDao
    {
        private readonly IDbConnection _conn;

        public object ByNumber(string number)
        {
            // ruleid: vygl.csharp.dapper.sql-string-format
            return _conn.Query<object>(string.Format("SELECT * FROM Invoices WHERE Number = '{0}'", number));
        }

        public int Void(string id)
        {
            // ruleid: vygl.csharp.dapper.sql-string-format
            return _conn.Execute(String.Format("UPDATE Invoices SET Void = 1 WHERE Id = {0}", id));
        }

        public object Cmd(string year)
        {
            // ruleid: vygl.csharp.dapper.sql-string-format
            var cmd = new CommandDefinition(string.Format("SELECT * FROM Invoices WHERE Year = {0}", year));
            return _conn.Query<object>(cmd);
        }

        public object Safe(string number)
        {
            // ok: vygl.csharp.dapper.sql-string-format
            return _conn.Query<object>("SELECT * FROM Invoices WHERE Number = @number", new { number });
        }
    }
}
