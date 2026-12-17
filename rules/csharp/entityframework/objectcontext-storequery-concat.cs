using System.Data.Objects;

class ObjectContextFixtures
{
    static void Vulnerable(ObjectContext ctx, string input)
    {
        // ruleid: vygl.csharp.entityframework.objectcontext-storequery-concat
        ctx.ExecuteStoreQuery<User>("SELECT * FROM Users WHERE Id=" + input);
        // ruleid: vygl.csharp.entityframework.objectcontext-storequery-concat
        ctx.ExecuteStoreCommand("DELETE FROM Users WHERE Id=" + input);
        // ruleid: vygl.csharp.entityframework.objectcontext-storequery-concat
        ctx.ExecuteStoreQuery<User>($"SELECT * FROM Users WHERE Id={input}");
        // ruleid: vygl.csharp.entityframework.objectcontext-storequery-concat
        ctx.ExecuteStoreCommand(string.Format("DELETE FROM Users WHERE Id={0}", input));
    }

    static void Safe(ObjectContext ctx, string input)
    {
        // ok: vygl.csharp.entityframework.objectcontext-storequery-concat
        ctx.ExecuteStoreQuery<User>("SELECT * FROM Users WHERE Id={0}", input);
        // ok: vygl.csharp.entityframework.objectcontext-storequery-concat
        ctx.ExecuteStoreCommand("DELETE FROM Users WHERE Id=@id", new ObjectParameter("id", input));
    }
}
