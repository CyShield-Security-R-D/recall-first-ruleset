class SessionsController < ApplicationController
  def after_login
    target = params[:return_to]
    # ruleid: vygl.ruby.rails.open-redirect
    redirect_to target
  end

  def go
    # ruleid: vygl.ruby.rails.open-redirect
    redirect_to params[:url]
  end

  def bounce
    dest = params[:next]
    # ruleid: vygl.ruby.rails.open-redirect
    redirect_back fallback_location: dest
  end

  def safe_fixed
    # ok: vygl.ruby.rails.open-redirect
    redirect_to root_path
  end

  def safe_only_path
    # ok: vygl.ruby.rails.open-redirect
    redirect_to dashboard_path
  end
end
