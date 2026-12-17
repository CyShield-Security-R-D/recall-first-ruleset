package com.example.mapper;

import org.apache.ibatis.annotations.Insert;
import org.apache.ibatis.annotations.SelectKey;
import org.apache.ibatis.annotations.Param;

public interface DocumentMapper {

    // ruleid: vygl.java.mybatis.selectkey-dollar-substitution
    @SelectKey(statement = "SELECT nextval('${seq}')", keyProperty = "id", before = true, resultType = long.class)
    @Insert("INSERT INTO documents (id, title) VALUES (#{id}, #{title})")
    int insertWithSeq(@Param("seq") String seq, @Param("title") String title);

    // ok: vygl.java.mybatis.selectkey-dollar-substitution
    @SelectKey(statement = "SELECT nextval('doc_seq')", keyProperty = "id", before = true, resultType = long.class)
    @Insert("INSERT INTO documents (id, title) VALUES (#{id}, #{title})")
    int insertSafe(@Param("title") String title);
}
