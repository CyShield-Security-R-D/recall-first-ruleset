package com.example.mapper;

import org.apache.ibatis.annotations.Select;
import org.apache.ibatis.annotations.Param;

import java.util.List;

public interface ProductMapper {

    // ruleid: vygl.java.mybatis.like-dollar-substitution
    @Select("SELECT * FROM products WHERE name LIKE '%${kw}%'")
    List<Object> search(@Param("kw") String kw);

    // ruleid: vygl.java.mybatis.like-dollar-substitution
    @Select({"SELECT * FROM products", "WHERE description LIKE '${kw}%'"})
    List<Object> searchPrefix(@Param("kw") String kw);

    // ok: vygl.java.mybatis.like-dollar-substitution
    @Select("SELECT * FROM products WHERE name LIKE CONCAT('%', #{kw}, '%')")
    List<Object> searchSafe(@Param("kw") String kw);
}
