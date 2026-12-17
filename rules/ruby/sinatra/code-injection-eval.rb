require "sinatra"

get "/calc" do
  expr = params[:expr]
  # ruleid: vygl.ruby.sinatra.code-injection-eval
  eval(expr)
end

get "/instance" do
  code = params[:code]
  obj = Object.new
  # ruleid: vygl.ruby.sinatra.code-injection-eval
  obj.instance_eval(code)
end

get "/dispatch" do
  meth = params[:method]
  service = SomeService.new
  # ruleid: vygl.ruby.sinatra.code-injection-eval
  service.send(meth)
end

get "/pubsend" do
  action = request.params["action"]
  # ruleid: vygl.ruby.sinatra.code-injection-eval
  handler.public_send(action)
end

get "/safe_dispatch" do
  action = params[:action]
  # ok: vygl.ruby.sinatra.code-injection-eval
  worker.send(:refresh) if action == "refresh"
end

get "/safe_const" do
  # ok: vygl.ruby.sinatra.code-injection-eval
  eval("1 + 1")
end
