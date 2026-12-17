class AnalyticsController < ApplicationController
  def projection
    cols = params[:columns]
    # ruleid: vygl.ruby.activerecord.select-string-interpolation
    Event.select(cols)
  end

  def computed
    # ruleid: vygl.ruby.activerecord.select-string-interpolation
    Event.select("id, #{params[:expr]} AS total")
  end

  def aliased
    field = params[:field]
    # ruleid: vygl.ruby.activerecord.select-string-interpolation
    Event.select("count(" + field + ") AS c")
  end

  # ok: vygl.ruby.activerecord.select-string-interpolation
  def safe_symbols
    Event.select(:id, :name, :created_at)
  end

  # ok: vygl.ruby.activerecord.select-string-interpolation
  def safe_static_string
    Event.select("id, name")
  end
end
