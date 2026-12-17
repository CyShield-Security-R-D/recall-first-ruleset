package com.example.mapper;

import org.apache.ibatis.annotations.Select;
import org.apache.ibatis.annotations.Delete;
import org.apache.ibatis.annotations.Param;

import java.util.List;

public interface MultiTenantMapper {

    // ruleid: vygl.java.mybatis.table-name-dollar-substitution
    @Select("SELECT * FROM ${tableName} WHERE id = #{id}")
    List<Object> selectFromTable(@Param("tableName") String tableName, @Param("id") long id);

    // ruleid: vygl.java.mybatis.table-name-dollar-substitution
    @Select("SELECT * FROM orders o JOIN ${tenant}_items i ON o.id = i.order_id")
    List<Object> joinTenant(@Param("tenant") String tenant);

    // ruleid: vygl.java.mybatis.table-name-dollar-substitution
    @Delete("DELETE FROM ${tableName} WHERE id = #{id}")
    int deleteFromTable(@Param("tableName") String tableName, @Param("id") long id);

    // ok: vygl.java.mybatis.table-name-dollar-substitution
    @Select("SELECT * FROM orders WHERE id = #{id}")
    List<Object> selectFixed(@Param("id") long id);
}
