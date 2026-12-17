require "sinatra"
require "erb"

get "/greet" do
  name = params[:name]
  # ruleid: vygl.ruby.sinatra.erb-template-injection
  ERB.new("Hello #{name}").result(binding)
end

get "/render" do
  tpl = params[:template]
  # ruleid: vygl.ruby.sinatra.erb-template-injection
  ERB.new(tpl).result(binding)
end

get "/build" do
  body = request.params["body"]
  # ruleid: vygl.ruby.sinatra.erb-template-injection
  engine = ERB.new(body)
  engine.result(binding)
end

get "/erubi" do
  src = params[:src]
  # ruleid: vygl.ruby.sinatra.erb-template-injection
  Erubi::Engine.new(src)
end

get "/safe_locals" do
  name = params[:name]
  # ok: vygl.ruby.sinatra.erb-template-injection
  ERB.new("Hello <%= username %>").result_with_hash(username: name)
end

get "/safe_static" do
  # ok: vygl.ruby.sinatra.erb-template-injection
  ERB.new("Static page, no user data").result(binding)
end
