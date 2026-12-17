use reqwest::ClientBuilder;

fn insecure_client() -> reqwest::Client {
    // ruleid: vygl.rust.web.disabled-tls-verification
    ClientBuilder::new().danger_accept_invalid_certs(true).build().unwrap()
}

fn insecure_hostnames() -> reqwest::Client {
    // ruleid: vygl.rust.web.disabled-tls-verification
    reqwest::Client::builder().danger_accept_invalid_hostnames(true).build().unwrap()
}

fn secure_client() -> reqwest::Client {
    // ok: vygl.rust.web.disabled-tls-verification
    ClientBuilder::new().use_rustls_tls().build().unwrap()
}
