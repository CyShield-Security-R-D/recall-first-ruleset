using System.Data;
using System.Threading.Tasks;
using Dapper;

namespace Vigil.Fixtures
{
    public class ProcDao
    {
        private readonly IDbConnection _conn;

        public object RunReport(string reportType)
        {
            // ruleid: vygl.csharp.dapper.stored-procedure-name-concat
            return _conn.Query<object>("usp_Report_" + reportType, commandType: CommandType.StoredProcedure);
        }

        public async Task<int> RunJob(string job)
        {
            // ruleid: vygl.csharp.dapper.stored-procedure-name-concat
            return await _conn.ExecuteAsync($"usp_Job_{job}", commandType: CommandType.StoredProcedure);
        }

        public object RunReportSafe(string reportType)
        {
            string proc = reportType == "sales" ? "usp_SalesReport" : "usp_DefaultReport";
            // ok: vygl.csharp.dapper.stored-procedure-name-concat
            return _conn.Query<object>(proc, new { }, commandType: CommandType.StoredProcedure);
        }

        public object RunFixedSafe(int id)
        {
            // ok: vygl.csharp.dapper.stored-procedure-name-concat
            return _conn.Query<object>("usp_GetUser", new { id }, commandType: CommandType.StoredProcedure);
        }
    }
}
