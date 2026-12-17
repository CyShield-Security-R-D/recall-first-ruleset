using System.Data;
using System.Data.SqlClient;
using System.Linq;
using Microsoft.EntityFrameworkCore;

namespace Orchard.Inventory
{
    public class CrateRepository
    {
        private readonly OrchardDb _db;
        private readonly SqlConnection _link;

        public int PurgeVariety(string variety)
        {
            // ruleid: vygl.csharp.injection.sqlinjection
            return _db.Database.ExecuteSqlRaw("DELETE FROM Crates WHERE Variety = '" + variety + "'");
        }

        public object CratesInRow(string rowCode)
        {
            string text = $"SELECT * FROM Crates WHERE RowCode = '{rowCode}'";
            // ruleid: vygl.csharp.injection.sqlinjection
            return _db.Crates.FromSqlRaw(text).ToList();
        }

        public object WeighCrate(string crateTag)
        {
            // ruleid: vygl.csharp.injection.sqlinjection
            var lookup = new SqlCommand("SELECT Weight FROM Crates WHERE Tag = '" + crateTag + "'", _link);
            return lookup.ExecuteScalar();
        }

        public void RenameOrchard(string newName, int orchardId)
        {
            SqlCommand update = _link.CreateCommand();
            // ruleid: vygl.csharp.injection.sqlinjection
            update.CommandText = "UPDATE Orchards SET Name = '" + newName + "' WHERE Id = " + orchardId;
            update.ExecuteNonQuery();
        }

        public DataTable HarvestReport(string season)
        {
            var sheet = new DataTable();
            // ruleid: vygl.csharp.injection.sqlinjection
            var filler = new SqlDataAdapter("SELECT * FROM Harvests WHERE Season = " + season, _link);
            filler.Fill(sheet);
            return sheet;
        }

        public int PurgeVarietySafely(string variety)
        {
            // ok: vygl.csharp.injection.sqlinjection
            return _db.Database.ExecuteSqlRaw("DELETE FROM Crates WHERE Variety = {0}", variety);
        }

        public object WeighCrateSafely(string crateTag)
        {
            // ok: vygl.csharp.injection.sqlinjection
            var lookup = new SqlCommand("SELECT Weight FROM Crates WHERE Tag = @tag", _link);
            lookup.Parameters.AddWithValue("@tag", crateTag);
            return lookup.ExecuteScalar();
        }

        public DataTable AllHarvests()
        {
            var sheet = new DataTable();
            // ok: vygl.csharp.injection.sqlinjection
            var filler = new SqlDataAdapter("SELECT * FROM Harvests ORDER BY PickedOn", _link);
            filler.Fill(sheet);
            return sheet;
        }

        public object CratesInRowLinq(string rowCode)
        {
            // ok: vygl.csharp.injection.sqlinjection
            return _db.Crates.Where(c => c.RowCode == rowCode).ToList();
        }
    }
}
