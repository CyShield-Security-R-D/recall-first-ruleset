class ListingsController < ApplicationController
  def index
    sort = params[:sort]
    # ruleid: vygl.ruby.activerecord.order-tainted
    Listing.order(sort)
  end

  def sorted
    # ruleid: vygl.ruby.activerecord.order-tainted
    Listing.order("#{params[:col]} #{params[:dir]}")
  end

  def with_direction
    direction = params[:direction]
    # ruleid: vygl.ruby.activerecord.order-tainted
    Listing.order("created_at " + direction)
  end

  # ok: vygl.ruby.activerecord.order-tainted
  def safe_symbol
    Listing.order(:created_at)
  end

  # ok: vygl.ruby.activerecord.order-tainted
  def safe_static
    Listing.order(created_at: :desc)
  end
end
