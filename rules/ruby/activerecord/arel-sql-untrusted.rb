class CatalogController < ApplicationController
  def sorted
    sort = params[:sort]
    # ruleid: vygl.ruby.activerecord.arel-sql-untrusted
    Product.order(Arel.sql(sort))
  end

  def computed_select
    # ruleid: vygl.ruby.activerecord.arel-sql-untrusted
    Product.select(Arel.sql("#{params[:expr]} AS computed"))
  end

  def literal_node
    fragment = params[:frag]
    # ruleid: vygl.ruby.activerecord.arel-sql-untrusted
    node = Arel::Nodes::SqlLiteral.new(fragment)
    Product.order(node)
  end

  # ok: vygl.ruby.activerecord.arel-sql-untrusted
  def safe_constant
    Product.order(Arel.sql("created_at DESC NULLS LAST"))
  end
end
