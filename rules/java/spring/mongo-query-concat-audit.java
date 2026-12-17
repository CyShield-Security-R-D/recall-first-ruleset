public class MongoQueryConcatAudit {
    public void bad(String taint) throws Exception {
        // ruleid: vygl.java.spring.mongo-query-concat-audit
        new org.springframework.data.mongodb.core.query.BasicQuery(taint);
    }

    public void good() throws Exception {
        // ok: vygl.java.spring.mongo-query-concat-audit
        new org.springframework.data.mongodb.core.query.BasicQuery("safe");
    }
}
