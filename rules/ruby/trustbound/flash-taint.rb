class MessagesController < ApplicationController
  # --- true positives ---

  def create
    msg = params[:message]
    # ruleid: vygl.ruby.trustbound.flash-taint
    flash[:notice] = msg
  end

  def now_message
    # ruleid: vygl.ruby.trustbound.flash-taint
    flash.now[:alert] = params[:err]
  end

  def notice_setter
    # ruleid: vygl.ruby.trustbound.flash-taint
    flash.notice = params[:notice]
  end

  def alert_setter
    err = request.params[:error]
    # ruleid: vygl.ruby.trustbound.flash-taint
    flash.alert = err
  end

  def now_notice_setter
    # ruleid: vygl.ruby.trustbound.flash-taint
    flash.now.notice = params[:n]
  end

  def store_flash
    # ruleid: vygl.ruby.trustbound.flash-taint
    flash.store(:k, params[:v])
  end

  def merge_flash
    # ruleid: vygl.ruby.trustbound.flash-taint
    flash.merge!(params.to_unsafe_h)
  end

  def redirect_with_notice
    name = params[:name]
    # ruleid: vygl.ruby.trustbound.flash-taint
    redirect_to root_path, notice: name
  end

  def redirect_with_alert
    err = JSON.parse(request.raw_post)["error"]
    # ruleid: vygl.ruby.trustbound.flash-taint
    redirect_to root_path, alert: err
  end

  def header_to_flash
    src = request.headers["X-Origin"]
    # ruleid: vygl.ruby.trustbound.flash-taint
    flash[:from] = src
  end

  # --- true negatives (ok) ---

  def safe_constant
    # ok: vygl.ruby.trustbound.flash-taint
    flash[:notice] = "Record created successfully."
  end

  def safe_i18n
    # ok: vygl.ruby.trustbound.flash-taint
    flash[:notice] = t(".created")
  end
end
