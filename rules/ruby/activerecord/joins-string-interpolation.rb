class OrdersController < ApplicationController
  def with_join
    table = params[:table]
    # ruleid: vygl.ruby.activerecord.joins-string-interpolation
    Order.joins("INNER JOIN #{table} ON #{table}.order_id = orders.id")
  end

  def custom
    cond = params[:on]
    # ruleid: vygl.ruby.activerecord.joins-string-interpolation
    Order.joins("LEFT JOIN payments ON " + cond)
  end

  def filtered
    region = params[:region]
    # ruleid: vygl.ruby.activerecord.joins-string-interpolation
    Order.joins("JOIN accounts ON accounts.id = orders.account_id AND accounts.region = '#{region}'")
  end

  # ok: vygl.ruby.activerecord.joins-string-interpolation
  def safe_association
    Order.joins(:account).where(accounts: { region: params[:region] })
  end

  # ok: vygl.ruby.activerecord.joins-string-interpolation
  def safe_static
    Order.joins("INNER JOIN payments ON payments.order_id = orders.id")
  end
end
