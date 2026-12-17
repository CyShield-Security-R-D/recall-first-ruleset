# SSRF / file-read via Kernel#open and URI.open with user-controlled URLs.
require "open-uri"
require "net/http"

class Fetcher
  def fetch(params)
    url = params[:url]
    # ruleid: vygl.ruby.ruby-stdlib.ssrf-open-uri
    body = open(url).read
    body
  end

  def kernel_open(params)
    # ruleid: vygl.ruby.ruby-stdlib.ssrf-open-uri
    Kernel.open(params[:url]).read
  end

  def fetch_uri(params)
    url = params.fetch(:target)
    # ruleid: vygl.ruby.ruby-stdlib.ssrf-open-uri
    URI.open(url) { |f| f.read }
  end

  def fetch_uri_parse(params)
    u = params.dig(:nested, :url)
    # ruleid: vygl.ruby.ruby-stdlib.ssrf-open-uri
    URI.parse(u).open.read
  end

  def fetch_net_http(params)
    endpoint = params[:endpoint]
    # ruleid: vygl.ruby.ruby-stdlib.ssrf-open-uri
    Net::HTTP.get(URI(endpoint))
  end

  def fetch_net_post(params)
    # ruleid: vygl.ruby.ruby-stdlib.ssrf-open-uri
    Net::HTTP.post(URI(params[:url]), "{}")
  end

  def fetch_from_env
    url = ENV["WEBHOOK_URL"]
    # ruleid: vygl.ruby.ruby-stdlib.ssrf-open-uri
    Net::HTTP.get_response(URI(url))
  end

  def fetch_from_argv
    target = ARGV[0]
    # ruleid: vygl.ruby.ruby-stdlib.ssrf-open-uri
    URI.open(target).read
  end

  def fetch_stdin
    url = gets
    # ruleid: vygl.ruby.ruby-stdlib.ssrf-open-uri
    open(url).read
  end

  def fetch_httparty(params)
    # ruleid: vygl.ruby.ruby-stdlib.ssrf-open-uri
    HTTParty.get(params[:url])
  end

  def fetch_faraday(params)
    # ruleid: vygl.ruby.ruby-stdlib.ssrf-open-uri
    Faraday.get(params[:url])
  end

  # Safe: only fetch from a fixed, trusted host.
  def safe_constant
    # ok: vygl.ruby.ruby-stdlib.ssrf-open-uri
    URI.open("https://api.internal.example.com/health").read
  end

  # Safe: host validated against an allow-list before the request.
  def safe_allowlist(params)
    host = params[:host]
    target =
      case host
      when "a" then "https://a.example.com"
      when "b" then "https://b.example.com"
      else "https://default.example.com"
      end
    # ok: vygl.ruby.ruby-stdlib.ssrf-open-uri
    Net::HTTP.get(URI(target))
  end
end
