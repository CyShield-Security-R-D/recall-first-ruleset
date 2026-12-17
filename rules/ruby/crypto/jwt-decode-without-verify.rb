require "jwt"

class BearerTokenReader
  def initialize(shared_key)
    @shared_key = shared_key
  end

  def peek_subject(raw)
    # ruleid: vygl.ruby.crypto.jwt-decode-without-verify
    claims, _header = JWT.decode(raw, nil, false)
    claims["sub"]
  end

  def tenant_of(raw)
    # ruleid: vygl.ruby.crypto.jwt-decode-without-verify
    body = JWT.decode(raw, @shared_key, false, algorithm: "HS256").first
    body["tenant"]
  end

  def roles_of(raw)
    # ruleid: vygl.ruby.crypto.jwt-decode-without-verify
    JWT.decode(raw, @shared_key, true, { algorithm: "HS256", verify: false })[0]["roles"]
  end

  def authenticated_subject(raw)
    # ok: vygl.ruby.crypto.jwt-decode-without-verify
    claims, _header = JWT.decode(raw, @shared_key, true, algorithm: "HS256")
    claims["sub"]
  end

  def with_expiry_leeway(raw)
    # ok: vygl.ruby.crypto.jwt-decode-without-verify
    JWT.decode(raw, @shared_key, true, { algorithm: "HS256", leeway: 30 })
  end

  def default_verification(raw)
    # ok: vygl.ruby.crypto.jwt-decode-without-verify
    JWT.decode(raw, @shared_key)
  end
end
