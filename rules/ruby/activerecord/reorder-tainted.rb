class FeedController < ApplicationController
  def index
    ordering = params[:order_by]
    # ruleid: vygl.ruby.activerecord.reorder-tainted
    Post.published.reorder(ordering)
  end

  def custom
    # ruleid: vygl.ruby.activerecord.reorder-tainted
    Post.all.reorder("#{params[:field]} ASC")
  end

  def from_header
    field = request.headers["X-Sort"]
    # ruleid: vygl.ruby.activerecord.reorder-tainted
    Post.all.reorder(field + " DESC")
  end

  # ok: vygl.ruby.activerecord.reorder-tainted
  def safe_static
    Post.all.reorder(published_at: :desc)
  end

  # ok: vygl.ruby.activerecord.reorder-tainted
  def safe_symbol
    Post.all.reorder(:title)
  end
end
