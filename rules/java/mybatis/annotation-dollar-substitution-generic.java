package com.example.mapper;

import org.apache.ibatis.annotations.Select;
import org.apache.ibatis.annotations.Param;

import java.util.List;

public interface CatalogMapper {

    // ruleid: vygl.java.mybatis.annotation-dollar-substitution-generic
    @Select("SELECT * FROM catalog WHERE col = ${col}")
    List<Object> byCol(@Param("col") String col);

    // ruleid: vygl.java.mybatis.annotation-dollar-substitution-generic
    @Select("<script>SELECT * FROM catalog WHERE x = ${val}</script>")
    List<Object> scripted(@Param("val") String val);

    // ok: vygl.java.mybatis.annotation-dollar-substitution-generic
    @Select("SELECT * FROM catalog WHERE col = #{col}")
    List<Object> byColSafe(@Param("col") String col);
}
