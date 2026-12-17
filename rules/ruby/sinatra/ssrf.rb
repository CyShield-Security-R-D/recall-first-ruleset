require "sinatra"
require "net/http"
require "open-uri"
require "httparty"

get "/fetch" do
  target = params[:url]
  # ruleid: vygl.ruby.sinatra.ssrf
  Net::HTTP.get(URI(target))
end

get "/proxy" do
  url = params[:url]
  # ruleid: vygl.ruby.sinatra.ssrf
  URI.open(url).read
end

get "/kernel_open" do
  # ruleid: vygl.ruby.sinatra.ssrf
  open(params[:url]).read
end

get "/net_post" do
  # ruleid: vygl.ruby.sinatra.ssrf
  Net::HTTP.post(URI(params[:url]), "{}")
end

get "/net_new" do
  host = params[:host]
  # ruleid: vygl.ruby.sinatra.ssrf
  Net::HTTP.new(host).get("/")
end

get "/webhook" do
  endpoint = request.params["endpoint"]
  # ruleid: vygl.ruby.sinatra.ssrf
  HTTParty.get(endpoint)
end

get "/httparty_delete" do
  # ruleid: vygl.ruby.sinatra.ssrf
  HTTParty.delete(params[:url])
end

get "/preview" do
  site = params[:site]
  # ruleid: vygl.ruby.sinatra.ssrf
  RestClient.get(site)
end

get "/rest_execute" do
  # ruleid: vygl.ruby.sinatra.ssrf
  RestClient::Request.execute(method: :get, url: params[:url])
end

get "/faraday" do
  # ruleid: vygl.ruby.sinatra.ssrf
  Faraday.get(params[:url])
end

get "/typhoeus" do
  # ruleid: vygl.ruby.sinatra.ssrf
  Typhoeus.post(params[:url], body: "")
end

get "/excon" do
  # ruleid: vygl.ruby.sinatra.ssrf
  Excon.get(request["target"])
end

get "/httpclient" do
  # ruleid: vygl.ruby.sinatra.ssrf
  HTTPClient.get_content(params[:url])
end

get "/http_rb" do
  # ruleid: vygl.ruby.sinatra.ssrf
  HTTP.get(params[:url])
end

get "/curl" do
  # ruleid: vygl.ruby.sinatra.ssrf
  Curl.get(params[:url])
end

get "/down" do
  # ruleid: vygl.ruby.sinatra.ssrf
  Down.download(params[:url])
end

ALLOWED_HOSTS = ["api.internal.example.com"].freeze

get "/safe_allowlist" do
  host = params[:host]
  # ok: vygl.ruby.sinatra.ssrf
  Net::HTTP.get(URI("https://api.internal.example.com/status")) if ALLOWED_HOSTS.include?(host)
end

get "/safe_const" do
  # ok: vygl.ruby.sinatra.ssrf
  HTTParty.get("https://api.example.com/health")
end
