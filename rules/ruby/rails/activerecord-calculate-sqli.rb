class BulkController < ApplicationController
  def check
    email = params[:email]
    # ruleid: vygl.ruby.rails.activerecord-calculate-sqli
    User.exists?("email = '#{email}'")
  end

  def bulk_update
    role = params[:role]
    # ruleid: vygl.ruby.rails.activerecord-calculate-sqli
    User.update_all("role = '#{role}'")
  end

  def bulk_delete
    status = params[:status]
    # ruleid: vygl.ruby.rails.activerecord-calculate-sqli
    Order.delete_all("status = '#{status}'")
  end

  def aggregate
    col = params[:col]
    # ruleid: vygl.ruby.rails.activerecord-calculate-sqli
    Order.sum("#{col}")
  end

  def safe_hash
    # ok: vygl.ruby.rails.activerecord-calculate-sqli
    User.exists?(email: params[:email])
  end

  def safe_static
    # ok: vygl.ruby.rails.activerecord-calculate-sqli
    Order.sum(:total)
  end
end
