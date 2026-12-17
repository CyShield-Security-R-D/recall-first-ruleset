package com.example.mapper;

import org.apache.ibatis.annotations.Update;
import org.apache.ibatis.annotations.Param;

public interface AccountMapper {

    // ruleid: vygl.java.mybatis.update-annotation-dollar-substitution
    @Update("UPDATE accounts SET status = '${status}' WHERE id = #{id}")
    int updateStatus(@Param("status") String status, @Param("id") long id);

    // ruleid: vygl.java.mybatis.update-annotation-dollar-substitution
    @Update({"UPDATE accounts SET balance = balance + ${amount}", "WHERE id = #{id}"})
    int addBalance(@Param("amount") String amount, @Param("id") long id);

    // ok: vygl.java.mybatis.update-annotation-dollar-substitution
    @Update("UPDATE accounts SET status = #{status} WHERE id = #{id}")
    int updateStatusSafe(@Param("status") String status, @Param("id") long id);
}
