package com.example.mapper;

public class SearchSqlProvider {

    public String buildSearch(final String keyword) {
        // ruleid: vygl.java.mybatis.provider-string-concat-return
        return "SELECT * FROM products WHERE name LIKE '%" + keyword + "%'";
    }

    public String buildOrder(final String column) {
        StringBuilder sb = new StringBuilder("SELECT * FROM products ORDER BY ");
        sb.append(column);
        // ruleid: vygl.java.mybatis.provider-string-concat-return
        return sb.toString();
    }

    public String buildSafe(final String keyword) {
        // ok: vygl.java.mybatis.provider-string-concat-return
        return "SELECT * FROM products WHERE name LIKE #{keyword}";
    }
}

// A benign string-utility class (no MyBatis provider role): concatenating a
// parameter into a returned String here is ordinary text handling, not SQL.
class StringUtils {

    public static String abbreviate(final String str, final String marker) {
        // ok: vygl.java.mybatis.provider-string-concat-return
        return str + marker;
    }
}
