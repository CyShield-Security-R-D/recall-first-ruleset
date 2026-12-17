require "jwt"

class PartnerHandoff
  def initialize(signing_key)
    @signing_key = signing_key
  end

  def token_for(account)
    # ruleid: vygl.ruby.crypto.jwt-exposed-credentials
    JWT.encode({ sub: account.id, password: account.password_digest }, @signing_key, "HS256")
  end

  def integration_token(integration)
    # ruleid: vygl.ruby.crypto.jwt-exposed-credentials
    JWT.encode({ "iss" => "billing", "api_key" => integration.key }, @signing_key)
  end

  def oauth_bridge(grant)
    bridge_claims = { aud: "reporting", refresh_token: grant.refresh, exp: grant.expires_at.to_i }
    # ruleid: vygl.ruby.crypto.jwt-exposed-credentials
    JWT.encode(bridge_claims, @signing_key, "HS384")
  end

  def session_token(account)
    # ok: vygl.ruby.crypto.jwt-exposed-credentials
    JWT.encode({ sub: account.id, role: account.role, iat: Time.now.to_i }, @signing_key, "HS256")
  end

  def reset_link_token(account)
    reset_claims = { sub: account.id, purpose: "password_reset" }
    # ok: vygl.ruby.crypto.jwt-exposed-credentials
    JWT.encode(reset_claims, @signing_key, "HS256")
  end

  def rotation_notice(account)
    # ok: vygl.ruby.crypto.jwt-exposed-credentials
    JWT.encode({ sub: account.id, password_changed_at: account.rotated_at.to_i }, @signing_key)
  end
end
