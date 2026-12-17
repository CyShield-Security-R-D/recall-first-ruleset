require "jwt"

module WebhookTokens
  def self.sign_event(event)
    # ruleid: vygl.ruby.crypto.jwt-hardcoded-secret
    JWT.encode({ evt: event.id }, "s3cr3t-webhook-key", "HS256")
  end

  def self.read_event(raw)
    # ruleid: vygl.ruby.crypto.jwt-hardcoded-secret
    JWT.decode(raw, "s3cr3t-webhook-key", true, algorithm: "HS256").first
  end

  def self.unsigned_ping(seq)
    # ruleid: vygl.ruby.crypto.jwt-hardcoded-secret
    JWT.encode({ seq: seq }, nil, "none")
  end

  def self.sign_receipt(receipt)
    receipt_key = "receipts-2021-static"
    # ruleid: vygl.ruby.crypto.jwt-hardcoded-secret
    JWT.encode({ rid: receipt.id }, receipt_key, "HS256")
  end

  def self.sign_from_env(event)
    # ok: vygl.ruby.crypto.jwt-hardcoded-secret
    JWT.encode({ evt: event.id }, ENV.fetch("WEBHOOK_JWT_KEY"), "HS256")
  end

  def self.read_with_credentials(raw)
    vault_key = Rails.application.credentials.dig(:webhooks, :jwt_key)
    # ok: vygl.ruby.crypto.jwt-hardcoded-secret
    JWT.decode(raw, vault_key, true, algorithm: "HS256")
  end

  def self.read_federated(raw, keyset)
    # ok: vygl.ruby.crypto.jwt-hardcoded-secret
    JWT.decode(raw, nil, true, algorithms: ["RS256"], jwks: keyset)
  end
end
