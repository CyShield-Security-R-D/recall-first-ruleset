package com.example.mapper;

import org.apache.ibatis.annotations.Insert;
import org.apache.ibatis.annotations.Param;

public interface AuditMapper {

    // ruleid: vygl.java.mybatis.insert-annotation-dollar-substitution
    @Insert("INSERT INTO audit_log (action) VALUES ('${action}')")
    int log(@Param("action") String action);

    // ruleid: vygl.java.mybatis.insert-annotation-dollar-substitution
    @Insert({"INSERT INTO audit_log (action, actor)", "VALUES (#{action}, '${actor}')"})
    int logWithActor(@Param("action") String action, @Param("actor") String actor);

    // ok: vygl.java.mybatis.insert-annotation-dollar-substitution
    @Insert("INSERT INTO audit_log (action) VALUES (#{action})")
    int logSafe(@Param("action") String action);
}
