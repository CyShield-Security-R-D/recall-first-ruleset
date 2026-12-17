using System.Data;
using Dapper;
using Microsoft.AspNetCore.Http;

namespace Vigil.Fixtures
{
    public class ReportDao
    {
        private readonly IDbConnection _conn;

        public object Run(HttpRequest request)
        {
            string region = request.Query["region"];
            // ruleid: vygl.csharp.dapper.request-to-commanddefinition-taint
            var cmd = new CommandDefinition("SELECT * FROM Sales WHERE Region = '" + region + "'");
            return _conn.Query<object>(cmd);
        }

        public int Wipe(HttpRequest request)
        {
            string id = request.Form["id"];
            // ruleid: vygl.csharp.dapper.request-to-commanddefinition-taint
            var cmd = new CommandDefinition($"DELETE FROM Sales WHERE Id = {id}", flags: CommandFlags.None);
            return _conn.Execute(cmd);
        }

        public object RunSafe(HttpRequest request)
        {
            string region = request.Query["region"];
            // ok: vygl.csharp.dapper.request-to-commanddefinition-taint
            var cmd = new CommandDefinition("SELECT * FROM Sales WHERE Region = @region", new { region });
            return _conn.Query<object>(cmd);
        }
    }
}
