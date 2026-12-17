package com.example.web;

import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.namedparam.NamedParameterJdbcTemplate;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;
import javax.servlet.http.HttpServletRequest;
import java.util.Collections;
import java.util.List;
import java.util.Map;

@RestController
class AccountController {

    private final JdbcTemplate jdbc;
    private NamedParameterJdbcTemplate namedJdbc;

    AccountController(JdbcTemplate jdbc) {
        this.jdbc = jdbc;
    }

    @GetMapping("/accounts")
    public List<Map<String, Object>> search(@RequestParam String name) {
        // ruleid: vygl.java.spring.jdbctemplate-sqli
        return jdbc.queryForList("SELECT * FROM accounts WHERE name = '" + name + "'");
    }

    @GetMapping("/accounts/builder")
    public List<Map<String, Object>> searchBuilder(@RequestParam String name) {
        StringBuilder sb = new StringBuilder("SELECT * FROM accounts WHERE name = '");
        sb.append(name).append("'");
        // ruleid: vygl.java.spring.jdbctemplate-sqli
        return jdbc.queryForList(sb.toString());
    }

    @GetMapping("/accounts/named")
    public List<Map<String, Object>> searchNamed(@RequestParam String name) {
        String sql = "SELECT * FROM accounts WHERE name = '" + name + "'";
        // ruleid: vygl.java.spring.jdbctemplate-sqli
        return namedJdbc.queryForList(sql, Collections.emptyMap());
    }

    @GetMapping("/accounts/servlet")
    public int countServlet(HttpServletRequest req) {
        String name = req.getParameter("name");
        // ruleid: vygl.java.spring.jdbctemplate-sqli
        return jdbc.queryForInt("SELECT count(*) FROM accounts WHERE name = '" + name + "'");
    }

    @GetMapping("/accounts/path")
    public int delPath(@PathVariable String id) {
        // ruleid: vygl.java.spring.jdbctemplate-sqli
        return jdbc.update("DELETE FROM accounts WHERE id = " + id);
    }

    @GetMapping("/accounts/safe")
    public List<Map<String, Object>> searchSafe(@RequestParam String name) {
        // ok: vygl.java.spring.jdbctemplate-sqli
        return jdbc.queryForList("SELECT * FROM accounts WHERE name = ?", name);
    }
}
