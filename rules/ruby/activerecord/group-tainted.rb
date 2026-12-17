class StatsController < ApplicationController
  def grouped
    dimension = params[:by]
    # ruleid: vygl.ruby.activerecord.group-tainted
    Order.group(dimension).count
  end

  def interpolated
    # ruleid: vygl.ruby.activerecord.group-tainted
    Order.group("DATE(#{params[:trunc]})").sum(:total)
  end

  def concatenated
    g = params[:group]
    # ruleid: vygl.ruby.activerecord.group-tainted
    Order.group("region, " + g).count
  end

  # ok: vygl.ruby.activerecord.group-tainted
  def safe_symbol
    Order.group(:region).count
  end

  # ok: vygl.ruby.activerecord.group-tainted
  def safe_static
    Order.group("region, status").count
  end
end
