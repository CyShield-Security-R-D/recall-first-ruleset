require "sinatra"

class App < Sinatra::Base
  # ruleid: vygl.ruby.sinatra.disabled-rack-protection
  disable :protection

  # ruleid: vygl.ruby.sinatra.disabled-rack-protection
  set :protection, false

  # ruleid: vygl.ruby.sinatra.disabled-rack-protection
  set :protection, except: [:json_csrf, :session_hijacking]

  # ruleid: vygl.ruby.sinatra.disabled-rack-protection
  use Rack::Protection, except: [:remote_token]

  # ok: vygl.ruby.sinatra.disabled-rack-protection
  enable :protection

  # ok: vygl.ruby.sinatra.disabled-rack-protection
  use Rack::Protection
end
