package com.example.service;

import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.stereotype.Service;

@Service
class DocumentService {

    private static final String ROLE = "ADMIN";

    // ruleid: vygl.java.spring.preauthorize-concat
    @PreAuthorize("hasRole('" + ROLE + "')")
    public void deleteConcat(Long id) { }

    // ok: vygl.java.spring.preauthorize-concat
    @PreAuthorize("hasRole('ADMIN') and #ownerId == authentication.name")
    public void deleteSafe(String ownerId) { }
}
