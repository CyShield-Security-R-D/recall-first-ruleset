class DownloadsController < ApplicationController
  # --- true positives ---

  def set_filename
    name = params[:filename]
    # ruleid: vygl.ruby.trustbound.response-header-taint
    headers["Content-Disposition"] = "attachment; filename=#{name}"
  end

  def set_via_response_headers
    loc = params[:next]
    # ruleid: vygl.ruby.trustbound.response-header-taint
    response.headers["Location"] = loc
  end

  def set_via_response_header
    val = params[:v]
    # ruleid: vygl.ruby.trustbound.response-header-taint
    response.header["X-Custom"] = val
  end

  def set_header_method
    val = request.params[:v]
    # ruleid: vygl.ruby.trustbound.response-header-taint
    response.set_header("X-Trace", val)
  end

  def set_cookie_header
    raw = params[:cookie]
    # ruleid: vygl.ruby.trustbound.response-header-taint
    response["Set-Cookie"] = raw
  end

  def reflect_referer
    ref = request.referer
    # ruleid: vygl.ruby.trustbound.response-header-taint
    headers["X-Origin"] = ref
  end

  def reflect_header
    incoming = request.headers["X-Forwarded-Host"]
    # ruleid: vygl.ruby.trustbound.response-header-taint
    response.headers["X-Host"] = incoming
  end

  def merge_headers
    # ruleid: vygl.ruby.trustbound.response-header-taint
    headers.merge!(params.to_unsafe_h)
  end

  def reflect_user_agent
    ua = request.user_agent
    # ruleid: vygl.ruby.trustbound.response-header-taint
    response["X-Seen-UA"] = ua
  end

  # --- true negatives (ok) ---

  def safe_constant_header
    # ok: vygl.ruby.trustbound.response-header-taint
    headers["Content-Type"] = "application/json"
  end

  def safe_server_value
    # ok: vygl.ruby.trustbound.response-header-taint
    response.headers["X-Request-Id"] = SecureRandom.uuid
  end
end
