using Microsoft.EntityFrameworkCore;

class SqlQueryRawFixtures
{
    static void VulnerableConcat(AppDbContext db, string status)
    {
        // ruleid: vygl.csharp.entityframework.sqlqueryraw-concat
        var rows = db.Database.SqlQueryRaw<Item>("SELECT * FROM Items WHERE Status=" + status);
        // ruleid: vygl.csharp.entityframework.sqlqueryraw-concat
        var rows2 = db.Database.SqlQueryRaw<Item>($"SELECT * FROM Items WHERE Status={status}");
        // ruleid: vygl.csharp.entityframework.sqlqueryraw-concat
        var rows3 = db.Database.SqlQueryRaw<Item>(string.Format("SELECT * FROM T WHERE S={0}", status));
        // ruleid: vygl.csharp.entityframework.sqlqueryraw-concat
        var rows4 = db.Items.SqlQueryRaw<Item>("SELECT * FROM Items WHERE Status=" + status);
        // ruleid: vygl.csharp.entityframework.sqlqueryraw-concat
        var rows5 = db.Items.SqlQueryRaw<Item>(string.Concat("SELECT * FROM T WHERE S=", status));
    }

    static void SafeVariants(AppDbContext db, string status)
    {
        // ok: vygl.csharp.entityframework.sqlqueryraw-concat
        var rows = db.Database.SqlQueryRaw<Item>("SELECT * FROM Items WHERE Status={0}", status);
        // ok: vygl.csharp.entityframework.sqlqueryraw-concat
        var rows2 = db.Database.SqlQuery<Item>($"SELECT * FROM Items WHERE Status={status}");
    }
}
