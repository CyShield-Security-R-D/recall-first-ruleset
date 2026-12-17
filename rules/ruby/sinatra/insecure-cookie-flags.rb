require "sinatra"

class App < Sinatra::Base
  # ruleid: vygl.ruby.sinatra.insecure-cookie-flags
  use Rack::Session::Cookie, key: "sid", secret: ENV["SECRET"], httponly: false

  # ruleid: vygl.ruby.sinatra.insecure-cookie-flags
  use Rack::Session::Cookie, key: "sid2", secret: ENV["SECRET"], secure: false

  get "/set" do
    # ruleid: vygl.ruby.sinatra.insecure-cookie-flags
    response.set_cookie("auth", value: "abc", secure: false)
    "ok"
  end

  # ok: vygl.ruby.sinatra.insecure-cookie-flags
  use Rack::Session::Cookie, key: "sid3", secret: ENV["SECRET"], httponly: true, secure: true

  get "/set_safe" do
    # ok: vygl.ruby.sinatra.insecure-cookie-flags
    response.set_cookie("auth", value: "abc", secure: true, httponly: true)
    "ok"
  end
end
