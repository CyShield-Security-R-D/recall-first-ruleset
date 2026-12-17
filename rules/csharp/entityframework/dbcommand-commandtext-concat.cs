using System.Data.Common;
using Microsoft.EntityFrameworkCore;

namespace Vigil.Fixtures
{
    public class RawAdoService
    {
        private readonly AppDbContext _db;

        public void Run(string status)
        {
            var conn = _db.Database.GetDbConnection();
            var cmd = conn.CreateCommand();

            // ruleid: vygl.csharp.entityframework.dbcommand-commandtext-concat
            cmd.CommandText = "SELECT * FROM Tickets WHERE Status = '" + status + "'";
            cmd.ExecuteNonQuery();
        }

        public void RunInterpolated(string status, DbCommand cmd)
        {
            // ruleid: vygl.csharp.entityframework.dbcommand-commandtext-concat
            cmd.CommandText = $"SELECT * FROM Tickets WHERE Status = '{status}'";
            cmd.ExecuteNonQuery();
        }

        public void RunSafe(string status, DbCommand cmd)
        {
            // ok: vygl.csharp.entityframework.dbcommand-commandtext-concat
            cmd.CommandText = "SELECT * FROM Tickets WHERE Status = @status";
            var p = cmd.CreateParameter();
            p.ParameterName = "@status";
            p.Value = status;
            cmd.Parameters.Add(p);
            cmd.ExecuteNonQuery();
        }

        public void RunConstantSplit(DbCommand cmd)
        {
            // ok: vygl.csharp.entityframework.dbcommand-commandtext-concat
            cmd.CommandText = "SELECT * FROM Tickets " + "ORDER BY CreatedAt";
            cmd.ExecuteNonQuery();
        }
    }
}
