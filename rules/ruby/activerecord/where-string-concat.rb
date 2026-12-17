class ProductsController < ApplicationController
  def search
    term = params[:q]
    # ruleid: vygl.ruby.activerecord.where-string-concat
    Product.where("name = '" + term + "'")
  end

  def by_sku
    # ruleid: vygl.ruby.activerecord.where-string-concat
    Product.where("sku = " + params[:sku])
  end

  def append_clause
    clause = "category = "
    # ruleid: vygl.ruby.activerecord.where-string-concat
    Product.where(clause + params[:cat])
  end

  def shovel
    base = params[:filter]
    # ruleid: vygl.ruby.activerecord.where-string-concat
    Product.where("active = true AND " << base)
  end

  # ok: vygl.ruby.activerecord.where-string-concat
  def safe_placeholder
    Product.where("name = ?", params[:q])
  end

  # ok: vygl.ruby.activerecord.where-string-concat
  def safe_static_concat
    Product.where("active = true" + " AND deleted = false")
  end
end
