require "sinatra"
require "net/http"
require "httparty"

get "/fetch" do
  http = Net::HTTP.new("api.example.com", 443)
  http.use_ssl = true
  # ruleid: vygl.ruby.sinatra.tls-verify-disabled
  http.verify_mode = OpenSSL::SSL::VERIFY_NONE
  http.get("/data")
end

get "/httparty" do
  # ruleid: vygl.ruby.sinatra.tls-verify-disabled
  HTTParty.get("https://api.example.com/data", verify: false)
end

get "/client" do
  # ruleid: vygl.ruby.sinatra.tls-verify-disabled
  client = SomeClient.new("https://api.example.com", ssl_verify: false)
  client.call
end

get "/safe" do
  http = Net::HTTP.new("api.example.com", 443)
  http.use_ssl = true
  # ok: vygl.ruby.sinatra.tls-verify-disabled
  http.verify_mode = OpenSSL::SSL::VERIFY_PEER
  http.get("/data")
end

get "/safe_httparty" do
  # ok: vygl.ruby.sinatra.tls-verify-disabled
  HTTParty.get("https://api.example.com/data")
end
