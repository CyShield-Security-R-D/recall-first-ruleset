use std::sync::Arc;

use rustls::{ClientConfig, RootCertStore};

fn scraper_tls(trust: RootCertStore) -> ClientConfig {
    let mut tls = ClientConfig::builder()
        .with_root_certificates(trust)
        .with_no_client_auth();
    // ruleid: vygl.rust.web.rustls-dangerous-verifier
    tls.dangerous().set_certificate_verifier(Arc::new(AcceptEverything));
    tls
}

fn probe_tls() -> ClientConfig {
    // ruleid: vygl.rust.web.rustls-dangerous-verifier
    let tls = ClientConfig::builder()
        .dangerous()
        .with_custom_certificate_verifier(Arc::new(AcceptEverything))
        .with_no_client_auth();
    tls
}

fn patch_existing(tls: &mut ClientConfig) {
    // ruleid: vygl.rust.web.rustls-dangerous-verifier
    let mut escape_hatch = ClientConfig::dangerous(tls);
    // ruleid: vygl.rust.web.rustls-dangerous-verifier
    escape_hatch.set_certificate_verifier(Arc::new(AcceptEverything));
}

fn strict_tls() -> ClientConfig {
    let mut trust = RootCertStore::empty();
    trust.extend(webpki_roots::TLS_SERVER_ROOTS.iter().cloned());
    // ok: vygl.rust.web.rustls-dangerous-verifier
    ClientConfig::builder()
        .with_root_certificates(trust)
        .with_no_client_auth()
}

fn strict_tls_with_alpn(trust: RootCertStore) -> ClientConfig {
    // ok: vygl.rust.web.rustls-dangerous-verifier
    let mut tls = ClientConfig::builder().with_root_certificates(trust).with_no_client_auth();
    // ok: vygl.rust.web.rustls-dangerous-verifier
    tls.alpn_protocols.push(b"h2".to_vec());
    tls
}
