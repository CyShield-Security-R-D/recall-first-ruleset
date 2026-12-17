# ruleid: vygl.ruby.rails.session-secret-hardcoded
Rails.application.config.secret_key_base = "9f1c0b7de44a2f6c81d3a5e07b62c9e4f0a1d8b3"

Intranet::Application.configure do
  # ruleid: vygl.ruby.rails.session-secret-hardcoded
  config.secret_token = "0d4e7a91c35b8f26a7e1d9c04b63f58e"
end

# ruleid: vygl.ruby.rails.session-secret-hardcoded
ActionController::Base.session = { :key => "_intranet_sid", :secret => "b81e2c6f40a97d35e1c8" }

# ruleid: vygl.ruby.rails.session-secret-hardcoded
Intranet::Application.config.session_store :cookie_store, key: "_intranet_sid", secret: "b81e2c6f40a97d35e1c8"

# ok: vygl.ruby.rails.session-secret-hardcoded
Rails.application.config.secret_key_base = ENV.fetch("SECRET_KEY_BASE")

Intranet::Application.configure do
  # ok: vygl.ruby.rails.session-secret-hardcoded
  config.secret_key_base = Rails.application.credentials.secret_key_base
end

# ok: vygl.ruby.rails.session-secret-hardcoded
Intranet::Application.config.session_store :cookie_store, key: "_intranet_sid", same_site: :lax

# ok: vygl.ruby.rails.session-secret-hardcoded
ActionController::Base.session = { :key => "_intranet_sid", :secret => ENV["SESSION_SECRET"] }
