class ReportsController < ApplicationController
  def custom
    # ruleid: vygl.ruby.activerecord.find-by-sql-tainted
    Report.find_by_sql("SELECT * FROM reports WHERE owner = '#{params[:owner]}'")
  end

  def by_status
    status = params[:status]
    # ruleid: vygl.ruby.activerecord.find-by-sql-tainted
    Report.find_by_sql("SELECT * FROM reports WHERE status = " + status)
  end

  def totals
    group = params[:group]
    # ruleid: vygl.ruby.activerecord.find-by-sql-tainted
    Report.count_by_sql("SELECT COUNT(*) FROM reports GROUP BY #{group}")
  end

  # ok: vygl.ruby.activerecord.find-by-sql-tainted
  def safe_static
    Report.find_by_sql("SELECT * FROM reports WHERE archived = false")
  end

  # ok: vygl.ruby.activerecord.find-by-sql-tainted
  def safe_sanitized
    Report.where(owner: params[:owner]).to_a
  end
end
