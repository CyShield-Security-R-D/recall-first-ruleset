class ReportsController < ApplicationController
  def index
    sort = params[:sort]
    # ruleid: vygl.ruby.rails.activerecord-order-sqli
    User.order(sort)
  end

  def re_sorted
    col = params[:col]
    # ruleid: vygl.ruby.rails.activerecord-order-sqli
    User.reorder("#{col} ASC")
  end

  def plucked
    field = params[:field]
    # ruleid: vygl.ruby.rails.activerecord-order-sqli
    User.pluck(field)
  end

  def grouped
    g = params[:group_by]
    # ruleid: vygl.ruby.rails.activerecord-order-sqli
    Order.group(g).count
  end

  def reselected
    # ruleid: vygl.ruby.rails.activerecord-order-sqli
    User.reselect(params[:cols])
  end

  def ordered_in
    # ruleid: vygl.ruby.rails.activerecord-order-sqli
    User.in_order_of(:id, params[:ids])
  end

  def safe_whitelist
    col = params[:sort] == "email" ? "email" : "name"
    # ok: vygl.ruby.rails.activerecord-order-sqli
    User.order(col)
  end

  def safe_symbol
    # ok: vygl.ruby.rails.activerecord-order-sqli
    User.order(:created_at)
  end
end
