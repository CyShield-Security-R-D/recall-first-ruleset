class RawSqlController < ApplicationController
  def run
    id = params[:id]
    # ruleid: vygl.ruby.activerecord.connection-execute-tainted
    ActiveRecord::Base.connection.execute("SELECT * FROM users WHERE id = #{id}")
  end

  def query
    name = params[:name]
    # ruleid: vygl.ruby.activerecord.connection-execute-tainted
    ActiveRecord::Base.connection.exec_query("SELECT * FROM users WHERE name = '" + name + "'")
  end

  def value
    # ruleid: vygl.ruby.activerecord.connection-execute-tainted
    ApplicationRecord.connection.select_value("SELECT COUNT(*) FROM logs WHERE level = '#{params[:level]}'")
  end

  def update_state
    state = params[:state]
    # ruleid: vygl.ruby.activerecord.connection-execute-tainted
    ActiveRecord::Base.connection.exec_update("UPDATE jobs SET state = '#{state}'")
  end

  def select_all_variant
    # ruleid: vygl.ruby.activerecord.connection-execute-tainted
    ActiveRecord::Base.connection.select_all("SELECT * FROM users WHERE id = #{params[:id]}")
  end

  def exec_delete_variant
    # ruleid: vygl.ruby.activerecord.connection-execute-tainted
    ActiveRecord::Base.connection.exec_delete("DELETE FROM logs WHERE host = '#{params[:host]}'")
  end

  def query_value_variant
    # ruleid: vygl.ruby.activerecord.connection-execute-tainted
    ActiveRecord::Base.connection.query_value("SELECT name FROM users WHERE id = #{request.GET[:id]}")
  end

  def insert_variant
    # ruleid: vygl.ruby.activerecord.connection-execute-tainted
    ActiveRecord::Base.connection.insert("INSERT INTO audit(note) VALUES('#{params[:note]}')")
  end

  # ok: vygl.ruby.activerecord.connection-execute-tainted
  def safe_static
    ActiveRecord::Base.connection.execute("SELECT 1")
  end
end
