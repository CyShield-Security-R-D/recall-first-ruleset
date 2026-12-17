require "sinatra"
require "sqlite3"

DB = SQLite3::Database.new("app.db")

get "/users" do
  name = params[:name]
  # ruleid: vygl.ruby.sinatra.sql-injection
  DB.execute("SELECT * FROM users WHERE name = '#{name}'")
end

get "/search" do
  q = params.fetch(:q)
  # ruleid: vygl.ruby.sinatra.sql-injection
  DB.query("SELECT * FROM posts WHERE title LIKE '" + q + "'")
end

get "/by_role" do
  role = params[:role]
  # ruleid: vygl.ruby.sinatra.sql-injection
  User.where("role = '#{role}'")
end

get "/lookup" do
  uid = request.params["id"]
  # ruleid: vygl.ruby.sinatra.sql-injection
  DB["SELECT * FROM users WHERE id = #{uid}"]
end

get "/safe" do
  name = params[:name]
  # ok: vygl.ruby.sinatra.sql-injection
  DB.execute("SELECT * FROM users WHERE name = ?", [name])
end

get "/safe_const" do
  # ok: vygl.ruby.sinatra.sql-injection
  DB.execute("SELECT * FROM users WHERE active = 1")
end
