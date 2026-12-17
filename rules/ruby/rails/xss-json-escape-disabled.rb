# XSS via JSON: HTML-entity escaping disabled, or raw to_json into markup.

module Config
  def self.boot(config)
    # ruleid: vygl.ruby.rails.xss-json-escape-disabled
    ActiveSupport.escape_html_entities_in_json = false
  end

  def self.boot_via_config(config)
    # ruleid: vygl.ruby.rails.xss-json-escape-disabled
    config.active_support.escape_html_entities_in_json = false
  end

  def self.boot_app(app)
    # ruleid: vygl.ruby.rails.xss-json-escape-disabled
    app.config.active_support.escape_html_entities_in_json = false
  end
end

class WidgetsController < ApplicationController
  def bootstrap
    @user = current_user
    # ruleid: vygl.ruby.rails.xss-json-escape-disabled
    raw(@user.to_json)
  end

  def bootstrap_opts
    @prefs = current_user.preferences
    # ruleid: vygl.ruby.rails.xss-json-escape-disabled
    raw(@prefs.to_json(only: [:name]))
  end

  def inline_script
    data = build_data
    # ruleid: vygl.ruby.rails.xss-json-escape-disabled
    data.to_json.html_safe
  end

  # ── OK: escaping left enabled, JSON rendered through safe channel ──────────

  def enable_escaping(config)
    # ok: vygl.ruby.rails.xss-json-escape-disabled
    ActiveSupport.escape_html_entities_in_json = true
  end

  def safe_render
    @user = current_user
    # ok: vygl.ruby.rails.xss-json-escape-disabled
    render json: @user
  end
end
