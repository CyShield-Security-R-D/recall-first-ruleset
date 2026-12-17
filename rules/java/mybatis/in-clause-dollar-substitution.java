package com.example.mapper;

import org.apache.ibatis.annotations.Select;
import org.apache.ibatis.annotations.Param;

import java.util.List;

public interface OrderMapper {

    // ruleid: vygl.java.mybatis.in-clause-dollar-substitution
    @Select("SELECT * FROM orders WHERE id IN (${ids})")
    List<Object> byIds(@Param("ids") String ids);

    // ruleid: vygl.java.mybatis.in-clause-dollar-substitution
    @Select({"SELECT * FROM orders", "WHERE status IN ( ${statuses} )"})
    List<Object> byStatuses(@Param("statuses") String statuses);

    // ok: vygl.java.mybatis.in-clause-dollar-substitution
    @Select("<script>SELECT * FROM orders WHERE id IN <foreach item='i' collection='ids' open='(' separator=',' close=')'>#{i}</foreach></script>")
    List<Object> byIdsSafe(@Param("ids") List<Long> ids);
}
