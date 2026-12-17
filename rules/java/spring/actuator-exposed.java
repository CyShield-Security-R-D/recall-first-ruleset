package com.example.config;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import java.util.HashSet;
import java.util.Set;

@Configuration
class ActuatorConfig {

    static class WebExposure {
        void setInclude(Set<String> ids) { }
    }

    @Bean
    WebExposure wideOpen() {
        WebExposure exposure = new WebExposure();
        // ruleid: vygl.java.spring.actuator-exposed
        exposure.setInclude(Set.of("*"));
        return exposure;
    }

    @Bean
    Set<String> dangerousSet() {
        Set<String> ids = new HashSet<>();
        // ruleid: vygl.java.spring.actuator-exposed
        ids.add("heapdump");
        return ids;
    }

    @Bean
    WebExposure minimal() {
        WebExposure exposure = new WebExposure();
        // ok: vygl.java.spring.actuator-exposed
        exposure.setInclude(Set.of("health", "info"));
        return exposure;
    }
}
