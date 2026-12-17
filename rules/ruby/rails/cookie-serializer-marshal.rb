# Cookie settings for the storefront app (initializer).
legacy_sessions = ENV["STOREFRONT_LEGACY_SESSIONS"] == "1"

# ruleid: vygl.ruby.rails.cookie-serializer-marshal
Storefront::Application.config.action_dispatch.cookies_serializer = :marshal

Storefront::Application.configure do
  # ruleid: vygl.ruby.rails.cookie-serializer-marshal
  config.action_dispatch.cookies_serializer = :hybrid if legacy_sessions
end

Rails.application.configure do
  # ruleid: vygl.ruby.rails.cookie-serializer-marshal
  config.cookies_serializer = :marshal unless Rails.env.production?
end

# ok: vygl.ruby.rails.cookie-serializer-marshal
Storefront::Application.config.action_dispatch.cookies_serializer = :json

Storefront::Application.configure do
  # ok: vygl.ruby.rails.cookie-serializer-marshal
  config.action_dispatch.cookies_serializer = :message_pack unless legacy_sessions
  # ok: vygl.ruby.rails.cookie-serializer-marshal
  config.action_dispatch.cookies_same_site_protection = :strict
end
