using System;
using System.Data;
using Dapper;

namespace Vigil.Fixtures
{
    public class LedgerDao
    {
        private readonly IDbConnection _conn;

        public object ByAccount(string account)
        {
            // ruleid: vygl.csharp.dapper.sql-string-concat-method
            return _conn.Query<object>(string.Concat("SELECT * FROM Ledger WHERE Account = '", account, "'"));
        }

        public int Close(string id)
        {
            // ruleid: vygl.csharp.dapper.sql-string-concat-method
            return _conn.Execute(String.Concat("UPDATE Ledger SET Closed = 1 WHERE Id = ", id));
        }

        public object Safe(string account)
        {
            // ok: vygl.csharp.dapper.sql-string-concat-method
            return _conn.Query<object>("SELECT * FROM Ledger WHERE Account = @account", new { account });
        }

        public object StaticConcatSafe()
        {
            // ok: vygl.csharp.dapper.sql-string-concat-method
            return _conn.Query<object>(string.Concat("SELECT * FROM Ledger ", "WHERE Active = 1"));
        }
    }
}
