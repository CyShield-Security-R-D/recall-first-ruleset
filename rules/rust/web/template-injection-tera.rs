use actix_web::{web, HttpResponse};
use tera::{Context, Tera};

async fn preview(q: web::Query<TemplateParams>, tera: web::Data<Tera>) -> HttpResponse {
    let raw = q.into_inner().template;
    let ctx = Context::new();
    // ruleid: vygl.rust.web.template-injection-tera
    let rendered = tera.render_str(&raw, &ctx).unwrap();
    HttpResponse::Ok().body(rendered)
}

async fn one_off(form: web::Form<TemplateParams>) -> HttpResponse {
    let raw = form.into_inner().template;
    // ruleid: vygl.rust.web.template-injection-tera
    let rendered = Tera::one_off(&raw, &Context::new(), true).unwrap();
    HttpResponse::Ok().body(rendered)
}

async fn safe_render(q: web::Query<TemplateParams>, tera: web::Data<Tera>) -> HttpResponse {
    let mut ctx = Context::new();
    ctx.insert("name", &q.into_inner().template);
    // ok: vygl.rust.web.template-injection-tera
    let rendered = tera.render("profile.html", &ctx).unwrap();
    HttpResponse::Ok().body(rendered)
}
