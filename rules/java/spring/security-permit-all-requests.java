package com.example.config;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.web.SecurityFilterChain;

@Configuration
class AuthzConfig {

    @Bean
    SecurityFilterChain wideOpen(HttpSecurity http) throws Exception {
        http.authorizeHttpRequests(auth ->
                // ruleid: vygl.java.spring.security-permit-all-requests
                auth.anyRequest().permitAll());
        return http.build();
    }

    @Bean
    SecurityFilterChain locked(HttpSecurity http) throws Exception {
        http.authorizeHttpRequests(auth ->
                // ok: vygl.java.spring.security-permit-all-requests
                auth.requestMatchers("/public/**").permitAll()
                    .anyRequest().authenticated());
        return http.build();
    }
}
