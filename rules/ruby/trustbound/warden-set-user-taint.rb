class SessionsController < ApplicationController
  # --- true positives ---

  def login_as
    target = params[:user]
    # ruleid: vygl.ruby.trustbound.warden-set-user-taint
    warden.set_user(target)
  end

  def env_warden
    uid = params[:uid]
    # ruleid: vygl.ruby.trustbound.warden-set-user-taint
    env["warden"].set_user(uid)
  end

  def env_warden_sq
    uid = params[:uid]
    # ruleid: vygl.ruby.trustbound.warden-set-user-taint
    env['warden'].set_user(uid)
  end

  def request_env_warden
    uid = request.params[:uid]
    # ruleid: vygl.ruby.trustbound.warden-set-user-taint
    request.env["warden"].set_user(uid)
  end

  def authenticate_bang
    scope = params[:scope]
    # ruleid: vygl.ruby.trustbound.warden-set-user-taint
    warden.authenticate!(scope)
  end

  def authenticate_soft
    scope = params[:scope]
    # ruleid: vygl.ruby.trustbound.warden-set-user-taint
    warden.authenticate(scope)
  end

  def warden_session_write
    val = params[:val]
    # ruleid: vygl.ruby.trustbound.warden-set-user-taint
    warden.session[:impersonating] = val
  end

  def devise_sign_in
    # ruleid: vygl.ruby.trustbound.warden-set-user-taint
    sign_in(User.find(params[:id]))
  end

  def devise_bypass
    u = params[:user]
    # ruleid: vygl.ruby.trustbound.warden-set-user-taint
    bypass_sign_in(u)
  end

  def sign_in_redirect
    u = request.headers["X-User"]
    # ruleid: vygl.ruby.trustbound.warden-set-user-taint
    sign_in_and_redirect(u)
  end

  def header_to_set_user
    u = request.headers["X-Impersonate"]
    # ruleid: vygl.ruby.trustbound.warden-set-user-taint
    warden.set_user(u)
  end

  # --- true negatives (ok) ---

  def safe_server_lookup
    user = User.find_by(authentication_token: server_generated_token)
    # ok: vygl.ruby.trustbound.warden-set-user-taint
    warden.set_user(user) if user
  end

  def safe_current
    # ok: vygl.ruby.trustbound.warden-set-user-taint
    sign_in(current_user)
  end
end
