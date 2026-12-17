require "sinatra"

get "/page" do
  tpl = params[:template]
  # ruleid: vygl.ruby.sinatra.dynamic-template-render
  erb tpl.to_sym
end

get "/view" do
  name = params[:view]
  # ruleid: vygl.ruby.sinatra.dynamic-template-render
  haml name
end

get "/show" do
  doc = request.params["doc"]
  # ruleid: vygl.ruby.sinatra.dynamic-template-render
  slim doc.to_sym
end

get "/liquid" do
  t = params[:t]
  # ruleid: vygl.ruby.sinatra.dynamic-template-render
  liquid t.to_sym
end

get "/markdown" do
  t = params.fetch(:t)
  # ruleid: vygl.ruby.sinatra.dynamic-template-render
  markdown t.to_sym
end

get "/erubi" do
  t = params[:t]
  # ruleid: vygl.ruby.sinatra.dynamic-template-render
  erubi t.to_sym
end

get "/builder" do
  t = request.env["HTTP_X_TPL"]
  # ruleid: vygl.ruby.sinatra.dynamic-template-render
  builder t.to_sym
end

get "/render" do
  t = params[:t]
  # ruleid: vygl.ruby.sinatra.dynamic-template-render
  render :erb, t.to_sym
end

get "/cookie" do
  t = request.cookies["tpl"]
  # ruleid: vygl.ruby.sinatra.dynamic-template-render
  erb t.to_sym
end

get "/safe_fixed" do
  # ok: vygl.ruby.sinatra.dynamic-template-render
  erb :dashboard
end

get "/safe_allowlist" do
  view = params[:view]
  # ok: vygl.ruby.sinatra.dynamic-template-render
  erb(view == "home" ? :home : :index)
end
