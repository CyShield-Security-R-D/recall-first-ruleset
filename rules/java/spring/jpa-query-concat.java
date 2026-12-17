package com.example.repo;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import java.util.List;

interface UserRepository extends JpaRepository<User, Long> {

    // ruleid: vygl.java.spring.jpa-query-concat
    @Query("SELECT u FROM User u WHERE u.name = '" + "name" + "'")
    List<User> findByNameConcat(String name);

    // ruleid: vygl.java.spring.jpa-query-concat
    @Query(value = "SELECT * FROM users WHERE name = '" + "x" + "'", nativeQuery = true)
    List<User> findByNameNativeConcat(String name);

    // ok: vygl.java.spring.jpa-query-concat
    @Query("SELECT u FROM User u WHERE u.name = :name")
    List<User> findByNameBound(@Param("name") String name);

    // ok: vygl.java.spring.jpa-query-concat
    @Query(value = "SELECT * FROM users WHERE id = ?1", nativeQuery = true)
    User findByIdNative(Long id);
}
