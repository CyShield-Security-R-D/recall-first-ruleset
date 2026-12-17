require "sinatra/base"
require "json"

class MyApp < Sinatra::Base
  # --- true positives ---

  post "/login" do
    role = params[:role]
    # ruleid: vygl.ruby.trustbound.rack-session-taint
    session[:role] = role
  end

  post "/set-user" do
    user_id = params["user_id"]
    # ruleid: vygl.ruby.trustbound.rack-session-taint
    session[:user_id] = user_id
  end

  post "/bulk" do
    data = params[:data]
    # ruleid: vygl.ruby.trustbound.rack-session-taint
    session.merge!(data)
  end

  post "/update" do
    prefs = request.POST["prefs"]
    # ruleid: vygl.ruby.trustbound.rack-session-taint
    session.update(prefs)
  end

  post "/rack-session" do
    tenant = params[:tenant]
    # ruleid: vygl.ruby.trustbound.rack-session-taint
    env["rack.session"][:tenant] = tenant
  end

  post "/request-session" do
    org = request.params[:org_id]
    # ruleid: vygl.ruby.trustbound.rack-session-taint
    request.session[:org_id] = org
  end

  post "/json-body" do
    body = JSON.parse(request.body.read)
    # ruleid: vygl.ruby.trustbound.rack-session-taint
    session[:payload] = body["user"]
  end

  post "/env-header" do
    tenant = env["HTTP_X_TENANT"]
    # ruleid: vygl.ruby.trustbound.rack-session-taint
    session[:tenant] = tenant
  end

  post "/rack-merge" do
    data = params[:data]
    # ruleid: vygl.ruby.trustbound.rack-session-taint
    env["rack.session"].merge!(data)
  end

  post "/req-store" do
    val = request.params[:v]
    # ruleid: vygl.ruby.trustbound.rack-session-taint
    request.session.store(:v, val)
  end

  post "/raw-post" do
    body = JSON.parse(request.raw_post)
    # ruleid: vygl.ruby.trustbound.rack-session-taint
    session[:data] = body["x"]
  end

  # --- true negatives (ok) ---

  post "/safe-login" do
    user = User.authenticate(login_email, login_password)
    # ok: vygl.ruby.trustbound.rack-session-taint
    session[:user_id] = user.id
  end

  get "/safe-token" do
    # ok: vygl.ruby.trustbound.rack-session-taint
    session[:csrf_token] = SecureRandom.hex(32)
  end

  get "/safe-flag" do
    # ok: vygl.ruby.trustbound.rack-session-taint
    session[:authenticated] = true
  end
end
