package com.example.mapper;

import org.apache.ibatis.jdbc.SQL;

public class UserSqlProvider {

    public String findByName(final String name) {
        return new SQL() {{
            SELECT("*");
            FROM("users");
            // ruleid: vygl.java.mybatis.selectprovider-sql-concat
            WHERE("name = '" + name + "'");
        }}.toString();
    }

    public String sortedBy(final String column) {
        return new SQL() {{
            SELECT("*");
            FROM("users");
            // ruleid: vygl.java.mybatis.selectprovider-sql-concat
            ORDER_BY(column);
        }}.toString();
    }

    public String findByNameSafe(final String name) {
        return new SQL() {{
            SELECT("*");
            FROM("users");
            // ok: vygl.java.mybatis.selectprovider-sql-concat
            WHERE("name = #{name}");
        }}.toString();
    }

    // calling a same-named method OUTSIDE a SQL builder block must not match
    public void notAQuery(String column, SomeBuilder b) {
        // ok: vygl.java.mybatis.selectprovider-sql-concat
        b.ORDER_BY(column);
    }

    interface SomeBuilder {
        void ORDER_BY(String s);
    }
}
