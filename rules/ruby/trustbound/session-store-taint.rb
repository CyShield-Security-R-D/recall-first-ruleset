class AuthController < ApplicationController
  # --- true positives ---

  def login
    user_id = params[:user_id]
    # ruleid: vygl.ruby.trustbound.session-store-taint
    session[:user_id] = user_id
  end

  def set_role
    role = params[:role]
    # ruleid: vygl.ruby.trustbound.session-store-taint
    session[:role] = role
  end

  def set_admin_flag
    # ruleid: vygl.ruby.trustbound.session-store-taint
    session[:admin] = params[:is_admin]
  end

  def merge_user_data
    # ruleid: vygl.ruby.trustbound.session-store-taint
    session.merge!(params[:prefs])
  end

  def bulk_store
    data = request.params[:user_data]
    # ruleid: vygl.ruby.trustbound.session-store-taint
    session.update(data)
  end

  def store_kv
    # ruleid: vygl.ruby.trustbound.session-store-taint
    session.store(:token, params[:token])
  end

  def json_data
    body = JSON.parse(request.body.read)
    # ruleid: vygl.ruby.trustbound.session-store-taint
    session[:payload] = body["user"]
  end

  def header_data
    org = request.headers["X-Organization-Id"]
    # ruleid: vygl.ruby.trustbound.session-store-taint
    session[:org_id] = org
  end

  def rack_env_data
    tenant = env["HTTP_X_TENANT"]
    # ruleid: vygl.ruby.trustbound.session-store-taint
    session[:tenant] = tenant
  end

  def replace_session
    # ruleid: vygl.ruby.trustbound.session-store-taint
    session.replace(params.to_unsafe_h)
  end

  def request_session_sink
    # ruleid: vygl.ruby.trustbound.session-store-taint
    request.session[:user_id] = params[:user_id]
  end

  def strong_params_source
    permitted = params.require(:user).permit(:role)
    # ruleid: vygl.ruby.trustbound.session-store-taint
    session[:role] = permitted[:role]
  end

  def raw_post_source
    body = JSON.parse(request.raw_post)
    # ruleid: vygl.ruby.trustbound.session-store-taint
    session[:data] = body["x"]
  end

  def cookie_source
    prev = cookies[:last_role]
    # ruleid: vygl.ruby.trustbound.session-store-taint
    session[:role] = prev
  end

  # --- true negatives (ok) ---

  def safe_server_side
    user = User.find_by(email: current_user_email)&.authenticate(current_password)
    # ok: vygl.ruby.trustbound.session-store-taint
    session[:user_id] = user.id if user
  end

  def safe_hardcoded_flag
    # ok: vygl.ruby.trustbound.session-store-taint
    session[:logged_in] = true
  end

  def safe_server_generated_token
    token = SecureRandom.hex(32)
    # ok: vygl.ruby.trustbound.session-store-taint
    session[:csrf_token] = token
  end
end
