use std::env;
use std::str::FromStr;

// hyper Uri parsed from a CLI argument, then requested.
async fn hyper_arg(client: hyper::Client<hyper::client::HttpConnector>) {
    let raw = env::args().nth(1).unwrap();
    // ruleid: vygl.rust.web.ssrf-hyper-lowlevel
    let uri = hyper::Uri::from_str(&raw).unwrap();
    // ruleid: vygl.rust.web.ssrf-hyper-lowlevel
    let _ = client.get(uri).await;
}

// hyper Uri via .parse turbofish from env.
async fn hyper_parse(client: hyper::Client<hyper::client::HttpConnector>) {
    let raw = std::env::var("TARGET").unwrap();
    // ruleid: vygl.rust.web.ssrf-hyper-lowlevel
    let uri = raw.parse::<hyper::Uri>().unwrap();
    // ruleid: vygl.rust.web.ssrf-hyper-lowlevel
    let _ = client.get(uri).await;
}

// hyper request() with a request built from input.
async fn hyper_request(client: hyper::Client<hyper::client::HttpConnector>, q: web::Query<P>) {
    let raw = q.into_inner();
    let req = build_req(raw);
    // ruleid: vygl.rust.web.ssrf-hyper-lowlevel
    let _ = client.request(req).await;
}

// curl easy interface url() set from env.
fn curl_easy() {
    let raw = env::var("FETCH_URL").unwrap();
    let mut easy = curl::easy::Easy::new();
    // ruleid: vygl.rust.web.ssrf-hyper-lowlevel
    easy.url(&raw).unwrap();
    easy.perform().unwrap();
}

// awc client get from request input.
async fn awc_fetch(q: web::Query<P>) {
    let raw = q.into_inner();
    let client = awc::Client::default();
    // ruleid: vygl.rust.web.ssrf-hyper-lowlevel
    let _ = client.get(raw.url).send().await;
}

// safe: constant uri.
async fn hyper_const(client: hyper::Client<hyper::client::HttpConnector>) {
    // ok: vygl.rust.web.ssrf-hyper-lowlevel
    let uri = hyper::Uri::from_str("http://localhost:8080/health").unwrap();
    let _ = client.get(uri).await;
}

// safe: validated before parse.
fn curl_validated() {
    let raw = env::var("FETCH_URL").unwrap();
    let safe = validate_url(&raw);
    let mut easy = curl::easy::Easy::new();
    // ok: vygl.rust.web.ssrf-hyper-lowlevel
    easy.url(&safe).unwrap();
}

fn build_req(p: P) -> hyper::Request<hyper::Body> {
    let _ = p;
    hyper::Request::default()
}

fn validate_url(u: &str) -> String {
    u.to_string()
}
