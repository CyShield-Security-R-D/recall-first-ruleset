use actix_session::SessionMiddleware;
use actix_web::cookie::Cookie;

fn build_cookie(token: &str) -> Cookie {
    // ruleid: vygl.rust.web.insecure-session-cookie
    Cookie::build("session", token.to_owned()).secure(false).finish()
}

fn build_session_mw(store: actix_session::storage::CookieSessionStore, key: actix_web::cookie::Key) -> SessionMiddleware<actix_session::storage::CookieSessionStore> {
    // ruleid: vygl.rust.web.insecure-session-cookie
    SessionMiddleware::builder(store, key).cookie_http_only(false).build()
}

fn secure_cookie(token: &str) -> Cookie {
    // ok: vygl.rust.web.insecure-session-cookie
    Cookie::build("session", token.to_owned())
        .secure(true)
        .http_only(true)
        .finish()
}
