class AnalyticsController < ApplicationController
  def by_status
    status = params[:status]
    # ruleid: vygl.ruby.rails.activerecord-find-by-sql
    User.find_by_sql("SELECT * FROM users WHERE status = '#{status}'")
  end

  def raw_count
    region = params[:region]
    # ruleid: vygl.ruby.rails.activerecord-find-by-sql
    User.count_by_sql("SELECT count(*) FROM users WHERE region = '#{region}'")
  end

  def raw_execute
    id = params[:id]
    # ruleid: vygl.ruby.rails.activerecord-find-by-sql
    ActiveRecord::Base.connection.execute("DELETE FROM logs WHERE id = #{id}")
  end

  def raw_select
    name = params[:name]
    # ruleid: vygl.ruby.rails.activerecord-find-by-sql
    ActiveRecord::Base.connection.select_all("SELECT * FROM t WHERE n = '#{name}'")
  end

  def safe_bind
    status = params[:status]
    # ok: vygl.ruby.rails.activerecord-find-by-sql
    User.find_by_sql(["SELECT * FROM users WHERE status = ?", status])
  end

  def safe_static
    # ok: vygl.ruby.rails.activerecord-find-by-sql
    User.find_by_sql("SELECT * FROM users WHERE active = true")
  end
end
