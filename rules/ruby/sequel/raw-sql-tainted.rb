class SequelRepo
  def initialize(db)
    @db = db
  end

  def drop(params)
    # ruleid: vygl.ruby.sequel.raw-sql-tainted
    @db.run("DROP TABLE #{params[:table]}")
  end

  def exec_concat(params)
    # ruleid: vygl.ruby.sequel.raw-sql-tainted
    @db.execute("DELETE FROM users WHERE id = " + params[:id])
  end

  def index_fetch(params)
    # ruleid: vygl.ruby.sequel.raw-sql-tainted
    @db["SELECT * FROM users WHERE name = '#{params[:name]}'"].all
  end

  def fetch_rows(params)
    # ruleid: vygl.ruby.sequel.raw-sql-tainted
    @db.fetch("SELECT * FROM logs WHERE host = '#{params[:host]}'").each { |r| r }
  end

  def shovel(params)
    # ruleid: vygl.ruby.sequel.raw-sql-tainted
    @db << "UPDATE jobs SET state = '#{params[:state]}'"
  end

  def with_sql_variant(params)
    ds = @db[:users]
    # ruleid: vygl.ruby.sequel.raw-sql-tainted
    ds.with_sql_all("SELECT * FROM users WHERE id = #{params[:id]}")
  end

  # ok: vygl.ruby.sequel.raw-sql-tainted
  def safe_placeholder(params)
    @db["SELECT * FROM users WHERE id = ?", params[:id]].all
  end

  # ok: vygl.ruby.sequel.raw-sql-tainted
  def safe_filter(params)
    @db[:users].where(id: params[:id]).all
  end
end
