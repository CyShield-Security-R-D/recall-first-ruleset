class MetricsController < ApplicationController
  def total
    col = params[:metric]
    # ruleid: vygl.ruby.activerecord.calculation-string-interpolation
    Order.sum(col)
  end

  def expr_sum
    # ruleid: vygl.ruby.activerecord.calculation-string-interpolation
    Order.sum("#{params[:expr]} * quantity")
  end

  def peak
    field = params[:field]
    # ruleid: vygl.ruby.activerecord.calculation-string-interpolation
    Order.maximum(field)
  end

  def custom_calc
    op = params[:op]
    # ruleid: vygl.ruby.activerecord.calculation-string-interpolation
    Order.calculate(:sum, op)
  end

  # ok: vygl.ruby.activerecord.calculation-string-interpolation
  def safe_symbol
    Order.sum(:total)
  end

  # ok: vygl.ruby.activerecord.calculation-string-interpolation
  def safe_max
    Order.maximum(:total)
  end
end
