use jsonwebtoken::{decode, Algorithm, DecodingKey, Validation};

fn build_insecure_validation() -> Validation {
    let mut v = Validation::default();
    // ruleid: vygl.rust.web.jwt-no-signature-validation
    v.insecure_disable_signature_validation();
    v
}

fn no_exp_check() -> Validation {
    let mut v = Validation::new(Algorithm::HS256);
    // ruleid: vygl.rust.web.jwt-no-signature-validation
    v.validate_exp = false;
    v
}

fn secure_validation() -> Validation {
    let mut v = Validation::new(Algorithm::RS256);
    // ok: vygl.rust.web.jwt-no-signature-validation
    v.set_audience(&["app.example.com"]);
    v
}
