require "open-uri"
require "net/http"

class ProxyController < ApplicationController
  def fetch
    url = params[:url]
    # ruleid: vygl.ruby.rails.ssrf
    body = URI.open(url).read
    render plain: body
  end

  def fetch_open
    target = params[:target]
    # ruleid: vygl.ruby.rails.ssrf
    open(target)
  end

  def kernel_open
    # ruleid: vygl.ruby.rails.ssrf
    Kernel.open(params[:target])
  end

  def uri_parse_open
    u = params.fetch(:url)
    # ruleid: vygl.ruby.rails.ssrf
    URI.parse(u).open.read
  end

  def net_http
    url = params[:url]
    # ruleid: vygl.ruby.rails.ssrf
    Net::HTTP.get(URI(url))
  end

  def net_http_response
    # ruleid: vygl.ruby.rails.ssrf
    Net::HTTP.get_response(URI(params[:url]))
  end

  def net_http_post
    # ruleid: vygl.ruby.rails.ssrf
    Net::HTTP.post(URI(params[:url]), "{}")
  end

  def net_http_new
    host = request.query_parameters[:host]
    # ruleid: vygl.ruby.rails.ssrf
    Net::HTTP.new(host, 80).get("/")
  end

  def httparty
    endpoint = params[:endpoint]
    # ruleid: vygl.ruby.rails.ssrf
    HTTParty.get(endpoint)
  end

  def httparty_post
    # ruleid: vygl.ruby.rails.ssrf
    HTTParty.post(params[:url], body: {})
  end

  def restclient
    # ruleid: vygl.ruby.rails.ssrf
    RestClient.get(params[:link])
  end

  def restclient_execute
    # ruleid: vygl.ruby.rails.ssrf
    RestClient::Request.execute(method: :get, url: params[:url])
  end

  def faraday
    # ruleid: vygl.ruby.rails.ssrf
    Faraday.get(params[:url])
  end

  def faraday_new
    conn = params[:url]
    # ruleid: vygl.ruby.rails.ssrf
    Faraday.new(url: conn).get
  end

  def typhoeus
    # ruleid: vygl.ruby.rails.ssrf
    Typhoeus.get(params[:url])
  end

  def excon
    # ruleid: vygl.ruby.rails.ssrf
    Excon.get(params[:url])
  end

  def httpclient
    # ruleid: vygl.ruby.rails.ssrf
    HTTPClient.get_content(params[:url])
  end

  def http_rb
    # ruleid: vygl.ruby.rails.ssrf
    HTTP.get(request.headers["X-Target"])
  end

  def curl
    # ruleid: vygl.ruby.rails.ssrf
    Curl.get(params[:url])
  end

  def down_download
    # ruleid: vygl.ruby.rails.ssrf
    Down.download(cookies[:src])
  end

  def safe_allowlist
    url = params[:provider] == "news" ? "https://api.news.example/v1" : "https://api.weather.example/v1"
    # ok: vygl.ruby.rails.ssrf
    HTTParty.get(url)
  end

  def safe_fixed
    # ok: vygl.ruby.rails.ssrf
    Net::HTTP.get(URI("https://api.internal.example/health"))
  end
end
