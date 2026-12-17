# SQL injection via string interpolation into raw query execution.

class UserRepo
  def initialize(db)
    @db = db
  end

  def find(params)
    id = params[:id]
    # ruleid: vygl.ruby.ruby-stdlib.sql-injection
    @db.execute("SELECT * FROM users WHERE id = #{id}")
  end

  def search(params)
    name = params.fetch(:name)
    # ruleid: vygl.ruby.ruby-stdlib.sql-injection
    @db.query("SELECT * FROM users WHERE name LIKE '%#{name}%'")
  end

  def by_email(params)
    email = params[:email]
    # ruleid: vygl.ruby.ruby-stdlib.sql-injection
    User.where("email = '#{email}'")
  end

  def raw_sql(params)
    role = params[:role]
    # ruleid: vygl.ruby.ruby-stdlib.sql-injection
    User.find_by_sql("SELECT * FROM users WHERE role = '#{role}'")
  end

  def exec_params_concat(params)
    # ruleid: vygl.ruby.ruby-stdlib.sql-injection
    @db.exec_params("SELECT * FROM t WHERE a = " + params[:a])
  end

  def sequel_run(params)
    # ruleid: vygl.ruby.ruby-stdlib.sql-injection
    @db.run("DROP TABLE #{params[:t]}")
  end

  def sequel_index(params)
    # ruleid: vygl.ruby.ruby-stdlib.sql-injection
    @db["SELECT * FROM users WHERE id = #{params[:id]}"]
  end

  # Safe: parameterized query with bind placeholder.
  def safe_bind(params)
    id = params[:id]
    # ok: vygl.ruby.ruby-stdlib.sql-injection
    User.where("id = ?", id)
  end

  # Safe: constant query, no user input.
  def safe_constant
    # ok: vygl.ruby.ruby-stdlib.sql-injection
    @db.execute("SELECT COUNT(*) FROM users")
  end
end
