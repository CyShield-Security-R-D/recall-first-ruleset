using System;

public class MongodbBsondocumentTaintAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.injection.mongodb-bsondocument-taint-audit
        BsonDocument.Parse(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.injection.mongodb-bsondocument-taint-audit
        BsonDocument.Parse("safe");
    }
}
