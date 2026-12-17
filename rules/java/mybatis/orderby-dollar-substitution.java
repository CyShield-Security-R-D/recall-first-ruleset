package com.example.mapper;

import org.apache.ibatis.annotations.Select;
import org.apache.ibatis.annotations.Param;

import java.util.List;

public interface ReportMapper {

    // ruleid: vygl.java.mybatis.orderby-dollar-substitution
    @Select("SELECT * FROM reports WHERE owner = #{owner} ORDER BY ${sortCol}")
    List<Report> listByOwner(@Param("owner") String owner, @Param("sortCol") String sortCol);

    // ruleid: vygl.java.mybatis.orderby-dollar-substitution
    @Select("SELECT * FROM reports ORDER BY ${col} ${dir}")
    List<Report> listSorted(@Param("col") String col, @Param("dir") String dir);

    // ruleid: vygl.java.mybatis.orderby-dollar-substitution
    @Select("SELECT category, COUNT(*) FROM reports GROUP BY ${groupCol}")
    List<Object[]> grouped(@Param("groupCol") String groupCol);

    // ok: vygl.java.mybatis.orderby-dollar-substitution
    @Select("SELECT * FROM reports WHERE owner = #{owner} ORDER BY created_at DESC")
    List<Report> listByOwnerSafe(@Param("owner") String owner);
}
