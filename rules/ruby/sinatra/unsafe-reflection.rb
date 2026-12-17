require "sinatra"

get "/build" do
  klass_name = params[:type]
  # ruleid: vygl.ruby.sinatra.unsafe-reflection
  klass = Object.const_get(klass_name)
  klass.new.to_s
end

get "/model" do
  model = params[:model]
  # ruleid: vygl.ruby.sinatra.unsafe-reflection
  record = model.constantize.find(1)
  record.to_json
end

get "/resolve" do
  name = request.params["class"]
  # ruleid: vygl.ruby.sinatra.unsafe-reflection
  Module.const_get(name)
end

get "/safe_allowlist" do
  type = params[:type]
  klass = { "user" => User, "post" => Post }[type]
  # ok: vygl.ruby.sinatra.unsafe-reflection
  klass&.new
end

get "/safe_const" do
  # ok: vygl.ruby.sinatra.unsafe-reflection
  Object.const_get("User")
end
