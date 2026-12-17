package com.example.web;

import org.springframework.data.mongodb.core.MongoTemplate;
import org.springframework.data.mongodb.core.query.BasicQuery;
import org.springframework.data.mongodb.core.query.Criteria;
import org.springframework.data.mongodb.core.query.Query;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;
import org.bson.Document;
import com.mongodb.BasicDBObject;
import javax.servlet.http.HttpServletRequest;
import java.util.List;

@RestController
class UserSearchController {

    private final MongoTemplate mongo;

    UserSearchController(MongoTemplate mongo) {
        this.mongo = mongo;
    }

    @GetMapping("/users")
    public List<Object> find(@RequestParam String username) {
        // ruleid: vygl.java.spring.mongo-query-concat
        BasicQuery q = new BasicQuery("{ username: '" + username + "' }");
        return mongo.find(q, Object.class);
    }

    @GetMapping("/users-doc")
    public Document parseDoc(@RequestParam String username) {
        // ruleid: vygl.java.spring.mongo-query-concat
        return Document.parse("{ username: '" + username + "' }");
    }

    @GetMapping("/users-dbo")
    public BasicDBObject parseDbo(@RequestParam String username) {
        // ruleid: vygl.java.spring.mongo-query-concat
        return BasicDBObject.parse("{ username: '" + username + "' }");
    }

    @GetMapping("/users-servlet")
    public List<Object> findServlet(HttpServletRequest req) {
        String username = req.getParameter("username");
        // ruleid: vygl.java.spring.mongo-query-concat
        BasicQuery q = new BasicQuery("{ username: '" + username + "' }");
        return mongo.find(q, Object.class);
    }

    @GetMapping("/users-safe")
    public List<Object> findSafe(@RequestParam String username) {
        // ok: vygl.java.spring.mongo-query-concat
        Query q = new Query(Criteria.where("username").is(username));
        return mongo.find(q, Object.class);
    }
}
