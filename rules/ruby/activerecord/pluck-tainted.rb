class ExportController < ApplicationController
  def columns
    field = params[:field]
    # ruleid: vygl.ruby.activerecord.pluck-tainted
    User.pluck(field)
  end

  def expression
    # ruleid: vygl.ruby.activerecord.pluck-tainted
    User.pluck("#{params[:col]}, email")
  end

  def two_cols
    a = params[:a]
    # ruleid: vygl.ruby.activerecord.pluck-tainted
    User.pluck(a, "email")
  end

  # ok: vygl.ruby.activerecord.pluck-tainted
  def safe_static
    User.pluck(:id, :email)
  end
end
