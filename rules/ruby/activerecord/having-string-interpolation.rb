class RevenueController < ApplicationController
  def top
    threshold = params[:min]
    # ruleid: vygl.ruby.activerecord.having-string-interpolation
    Order.group(:region).having("SUM(total) > #{threshold}")
  end

  def by_count
    # ruleid: vygl.ruby.activerecord.having-string-interpolation
    Order.group(:user_id).having("COUNT(*) >= " + params[:count])
  end

  def metric
    metric = params[:metric]
    # ruleid: vygl.ruby.activerecord.having-string-interpolation
    Order.group(:region).having("#{metric} > 100")
  end

  # ok: vygl.ruby.activerecord.having-string-interpolation
  def safe_bind
    Order.group(:region).having("SUM(total) > ?", params[:min])
  end

  # ok: vygl.ruby.activerecord.having-string-interpolation
  def safe_static
    Order.group(:region).having("SUM(total) > 1000")
  end
end
