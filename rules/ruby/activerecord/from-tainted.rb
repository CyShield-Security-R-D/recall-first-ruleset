class QueryController < ApplicationController
  def dynamic_table
    table = params[:table]
    # ruleid: vygl.ruby.activerecord.from-tainted
    Record.from(table)
  end

  def subquery
    # ruleid: vygl.ruby.activerecord.from-tainted
    Record.from("(SELECT * FROM #{params[:src]}) AS sub")
  end

  def aliased
    src = params[:src]
    # ruleid: vygl.ruby.activerecord.from-tainted
    Record.from(src + " AS t")
  end

  # ok: vygl.ruby.activerecord.from-tainted
  def safe_static
    Record.from("archived_records")
  end

  # ok: vygl.ruby.activerecord.from-tainted
  def safe_relation
    Record.from(Record.where(active: true), :active_records)
  end
end
