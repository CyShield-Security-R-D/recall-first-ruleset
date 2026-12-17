class CommentsHelper
  include ActionView::Helpers

  # ── html_safe on direct param ──────────────────────────────────────────────

  def banner
    msg = params[:msg]
    # ruleid: vygl.ruby.rails.xss-html-safe-raw
    msg.html_safe
  end

  def greeting
    # ruleid: vygl.ruby.rails.xss-html-safe-raw
    "Hello #{params[:name]}".html_safe
  end

  def chained
    # ruleid: vygl.ruby.rails.xss-html-safe-raw
    params[:bio].strip.html_safe
  end

  # ── raw() helper ───────────────────────────────────────────────────────────

  def note
    # ruleid: vygl.ruby.rails.xss-html-safe-raw
    raw(params[:note])
  end

  def raw_from_permit
    data = params.permit(:html)[:html]
    # ruleid: vygl.ruby.rails.xss-html-safe-raw
    raw(data)
  end

  # ── safe_concat ────────────────────────────────────────────────────────────

  def appended
    # ruleid: vygl.ruby.rails.xss-html-safe-raw
    safe_concat(params[:html])
  end

  def appended_cookie
    val = cookies[:token]
    # ruleid: vygl.ruby.rails.xss-html-safe-raw
    safe_concat(val)
  end

  # ── concat() ──────────────────────────────────────────────────────────────

  def buffered
    # ruleid: vygl.ruby.rails.xss-html-safe-raw
    concat(params[:fragment])
  end

  # ── safe_join ─────────────────────────────────────────────────────────────

  def joined
    items = params[:items]
    # ruleid: vygl.ruby.rails.xss-html-safe-raw
    safe_join(items)
  end

  # ── from cookies / session / flash ────────────────────────────────────────

  def from_session
    val = session[:username]
    # ruleid: vygl.ruby.rails.xss-html-safe-raw
    raw(val)
  end

  def from_flash
    msg = flash[:notice]
    # ruleid: vygl.ruby.rails.xss-html-safe-raw
    msg.html_safe
  end

  def from_referer
    ref = request.referer
    # ruleid: vygl.ruby.rails.xss-html-safe-raw
    raw(ref)
  end

  def from_header
    ua = request.headers["X-Custom-Header"]
    # ruleid: vygl.ruby.rails.xss-html-safe-raw
    ua.html_safe
  end

  # ── content_tag / tag ──────────────────────────────────────────────────────

  def tagged
    # ruleid: vygl.ruby.rails.xss-html-safe-raw
    content_tag(:div, params[:body])
  end

  def tagged_helper
    # ruleid: vygl.ruby.rails.xss-html-safe-raw
    tag(:span, params[:body])
  end

  # ── render inline / html / text ─────────────────────────────────────────────

  def rendered_inline
    # ruleid: vygl.ruby.rails.xss-html-safe-raw
    render inline: params[:tpl]
  end

  def rendered_html
    # ruleid: vygl.ruby.rails.xss-html-safe-raw
    render html: params[:fragment]
  end

  def rendered_text
    # ruleid: vygl.ruby.rails.xss-html-safe-raw
    render text: params[:body]
  end

  # ── link_to with tainted URL (javascript: URI) ──────────────────────────────

  def linked
    # ruleid: vygl.ruby.rails.xss-html-safe-raw
    link_to("Click", params[:url])
  end

  # ── new sources: dig / signed cookie / raw_post ─────────────────────────────

  def from_dig
    # ruleid: vygl.ruby.rails.xss-html-safe-raw
    raw(params.dig(:profile, :bio))
  end

  def from_signed_cookie
    val = cookies.signed[:pref]
    # ruleid: vygl.ruby.rails.xss-html-safe-raw
    val.html_safe
  end

  def from_raw_post
    body = request.raw_post
    # ruleid: vygl.ruby.rails.xss-html-safe-raw
    raw(body)
  end

  # ── OK: sanitized before marking safe ────────────────────────────────────

  def safe_sanitized
    # ok: vygl.ruby.rails.xss-html-safe-raw
    sanitize(params[:msg])
  end

  def safe_escaped
    # ok: vygl.ruby.rails.xss-html-safe-raw
    h(params[:msg])
  end

  def safe_cgi_escaped
    # ok: vygl.ruby.rails.xss-html-safe-raw
    CGI.escapeHTML(params[:msg])
  end

  def safe_static_markup
    # ok: vygl.ruby.rails.xss-html-safe-raw
    "<b>welcome</b>".html_safe
  end

  def safe_erb_escape
    # ok: vygl.ruby.rails.xss-html-safe-raw
    ERB::Util.html_escape(params[:name])
  end
end
