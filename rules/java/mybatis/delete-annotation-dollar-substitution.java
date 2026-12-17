package com.example.mapper;

import org.apache.ibatis.annotations.Delete;
import org.apache.ibatis.annotations.Param;

public interface SessionMapper {

    // ruleid: vygl.java.mybatis.delete-annotation-dollar-substitution
    @Delete("DELETE FROM sessions WHERE token = '${token}'")
    int deleteByToken(@Param("token") String token);

    // ruleid: vygl.java.mybatis.delete-annotation-dollar-substitution
    @Delete({"DELETE FROM sessions WHERE user_id = ${userId}"})
    int deleteByUser(@Param("userId") String userId);

    // ok: vygl.java.mybatis.delete-annotation-dollar-substitution
    @Delete("DELETE FROM sessions WHERE token = #{token}")
    int deleteByTokenSafe(@Param("token") String token);
}
