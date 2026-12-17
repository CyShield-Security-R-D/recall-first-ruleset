package com.example.mapper;

import org.apache.ibatis.annotations.Select;
import org.apache.ibatis.annotations.Param;

import java.util.List;

public interface UserMapper {

    // ruleid: vygl.java.mybatis.select-annotation-dollar-substitution
    @Select("SELECT * FROM users WHERE name = '${name}'")
    List<User> findByName(@Param("name") String name);

    // ruleid: vygl.java.mybatis.select-annotation-dollar-substitution
    @Select({"SELECT * FROM users WHERE id = ${id}"})
    User findById(@Param("id") String id);

    // safe: bound parameter via #{...}
    // ok: vygl.java.mybatis.select-annotation-dollar-substitution
    @Select("SELECT * FROM users WHERE name = #{name}")
    List<User> findByNameSafe(@Param("name") String name);

    // ok: vygl.java.mybatis.select-annotation-dollar-substitution
    @Select("SELECT COUNT(*) FROM users")
    long countAll();
}
