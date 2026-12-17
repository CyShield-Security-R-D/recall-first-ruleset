class PrefsController < ApplicationController
  # --- true positives ---

  def store_preference
    theme = params[:theme]
    # ruleid: vygl.ruby.trustbound.cookie-jar-taint
    cookies[:theme] = theme
  end

  def store_signed
    user_level = params[:level]
    # ruleid: vygl.ruby.trustbound.cookie-jar-taint
    cookies.signed[:user_level] = user_level
  end

  def store_encrypted
    org = params[:org]
    # ruleid: vygl.ruby.trustbound.cookie-jar-taint
    cookies.encrypted[:org_id] = org
  end

  def store_permanent
    lang = params[:lang]
    # ruleid: vygl.ruby.trustbound.cookie-jar-taint
    cookies.permanent[:locale] = lang
  end

  def store_signed_permanent
    role = params[:role]
    # ruleid: vygl.ruby.trustbound.cookie-jar-taint
    cookies.signed.permanent[:role] = role
  end

  def store_from_env
    tenant = request.env["HTTP_X_TENANT_ID"]
    # ruleid: vygl.ruby.trustbound.cookie-jar-taint
    cookies[:tenant_id] = tenant
  end

  def store_from_header
    tracking = request.headers["X-Tracking-Token"]
    # ruleid: vygl.ruby.trustbound.cookie-jar-taint
    cookies[:tracking] = tracking
  end

  def store_encrypted_permanent
    role = params[:role]
    # ruleid: vygl.ruby.trustbound.cookie-jar-taint
    cookies.encrypted.permanent[:role] = role
  end

  def store_permanent_signed
    tier = params[:tier]
    # ruleid: vygl.ruby.trustbound.cookie-jar-taint
    cookies.permanent.signed[:tier] = tier
  end

  def store_via_response
    val = params[:v]
    # ruleid: vygl.ruby.trustbound.cookie-jar-taint
    response.set_cookie("pref", val)
  end

  def store_from_raw_post
    val = request.raw_post
    # ruleid: vygl.ruby.trustbound.cookie-jar-taint
    cookies[:blob] = val
  end

  def store_from_request_cookie
    prev = request.cookies["theme"]
    # ruleid: vygl.ruby.trustbound.cookie-jar-taint
    cookies.signed[:theme] = prev
  end

  # --- true negatives (ok) ---

  def safe_server_value
    # ok: vygl.ruby.trustbound.cookie-jar-taint
    cookies[:session_token] = SecureRandom.hex(32)
  end

  def safe_constant_pref
    # ok: vygl.ruby.trustbound.cookie-jar-taint
    cookies[:app_version] = Rails.application.config.version
  end

  def safe_derived
    # ok: vygl.ruby.trustbound.cookie-jar-taint
    cookies.encrypted[:user_id] = current_user.id
  end
end
