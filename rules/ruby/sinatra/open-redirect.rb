require "sinatra"

get "/go" do
  url = params[:url]
  # ruleid: vygl.ruby.sinatra.open-redirect
  redirect(url)
end

get "/next" do
  dest = params[:next]
  # ruleid: vygl.ruby.sinatra.open-redirect
  redirect to(dest)
end

get "/return_to" do
  target = request.params["return_to"]
  # ruleid: vygl.ruby.sinatra.open-redirect
  headers["Location"] = target
  halt 302
end

get "/safe_fixed" do
  # ok: vygl.ruby.sinatra.open-redirect
  redirect("/dashboard")
end

get "/safe_allowlist" do
  page = params[:page]
  # ok: vygl.ruby.sinatra.open-redirect
  redirect(page == "profile" ? "/me" : "/")
end
