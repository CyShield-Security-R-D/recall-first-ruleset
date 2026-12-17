require "sinatra"
require "digest"
require "bcrypt"

post "/register" do
  password = params[:password]
  # ruleid: vygl.ruby.sinatra.weak-password-hash
  hashed = Digest::MD5.hexdigest(password)
  User.create(pw_hash: hashed)
end

post "/login" do
  user_password = params[:password]
  # ruleid: vygl.ruby.sinatra.weak-password-hash
  digest = Digest::SHA1.hexdigest(user_password)
  digest
end

get "/etag" do
  body = "static content"
  # ok: vygl.ruby.sinatra.weak-password-hash
  etag = Digest::MD5.hexdigest(body)
  etag
end

post "/register_safe" do
  password = params[:password]
  # ok: vygl.ruby.sinatra.weak-password-hash
  hashed = BCrypt::Password.create(password)
  User.create(pw_hash: hashed)
end
