use openssl::error::ErrorStack;
use openssl::ssl::{SslConnector, SslContext, SslMethod, SslVerifyMode};

fn telemetry_connector() -> Result<SslConnector, ErrorStack> {
    let mut cfg = SslConnector::builder(SslMethod::tls_client())?;
    // ruleid: vygl.rust.tls.openssl-ctx-verify-disabled
    cfg.set_verify(SslVerifyMode::NONE);
    Ok(cfg.build())
}

fn staging_context() -> Result<SslContext, ErrorStack> {
    let mut cfg = SslContext::builder(SslMethod::tls())?;
    // ruleid: vygl.rust.tls.openssl-ctx-verify-disabled
    cfg.set_verify(SslVerifyMode::empty());
    Ok(cfg.build())
}

fn relax(pool: &mut MailPool) {
    // ruleid: vygl.rust.tls.openssl-ctx-verify-disabled
    pool.ssl_context_mut().set_verify(openssl::ssl::SslVerifyMode::NONE);
}

fn production_connector(ca_bundle: &str) -> Result<SslConnector, ErrorStack> {
    let mut cfg = SslConnector::builder(SslMethod::tls_client())?;
    cfg.set_ca_file(ca_bundle)?;
    // ok: vygl.rust.tls.openssl-ctx-verify-disabled
    cfg.set_verify(SslVerifyMode::PEER);
    Ok(cfg.build())
}

fn mutual_tls_context() -> Result<SslContext, ErrorStack> {
    let mut cfg = SslContext::builder(SslMethod::tls_server())?;
    // ok: vygl.rust.tls.openssl-ctx-verify-disabled
    cfg.set_verify(SslVerifyMode::PEER | SslVerifyMode::FAIL_IF_NO_PEER_CERT);
    Ok(cfg.build())
}
