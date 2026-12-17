require "sinatra"

class App < Sinatra::Base
  enable :sessions

  # ruleid: vygl.ruby.sinatra.hardcoded-session-secret
  set :session_secret, "super_secret_dev_key_123"

  # ruleid: vygl.ruby.sinatra.hardcoded-session-secret
  use Rack::Session::Cookie, key: "rack.session", secret: "hardcoded_cookie_secret"

  # ok: vygl.ruby.sinatra.hardcoded-session-secret
  set :session_secret, ENV.fetch("SESSION_SECRET")

  # ok: vygl.ruby.sinatra.hardcoded-session-secret
  use Rack::Session::Cookie, key: "rack.session", secret: ENV["SESSION_SECRET"]
end
