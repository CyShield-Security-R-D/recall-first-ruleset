# Reflected XSS: request params written to the response without escaping.
require "cgi"
require "rack"

class App
  def call(env)
    request = Rack::Request.new(env)
    name = request.params["name"]
    response = Rack::Response.new
    # ruleid: vygl.ruby.ruby-stdlib.reflected-xss
    response.write("<h1>Hello #{name}</h1>")
    response.finish
  end

  def rack_tuple(params)
    q = params[:q]
    # ruleid: vygl.ruby.ruby-stdlib.reflected-xss
    [200, { "Content-Type" => "text/html" }, ["<p>You searched: #{q}</p>"]]
  end

  def cgi_out(cgi)
    msg = cgi.params["msg"]
    out = $stdout
    # ruleid: vygl.ruby.ruby-stdlib.reflected-xss
    out.puts("<div>#{msg}</div>")
  end

  def env_reflected(env)
    qs = env["QUERY_STRING"]
    response = Rack::Response.new
    # ruleid: vygl.ruby.ruby-stdlib.reflected-xss
    response.write("<p>Query: #{qs}</p>")
    response.finish
  end

  def path_info_reflected(env)
    path = env["PATH_INFO"]
    # ruleid: vygl.ruby.ruby-stdlib.reflected-xss
    [200, { "Content-Type" => "text/html" }, ["<p>Path: #{path}</p>"]]
  end

  def referer_reflected(env)
    ref = env["HTTP_REFERER"]
    response = Rack::Response.new
    # ruleid: vygl.ruby.ruby-stdlib.reflected-xss
    response.write("<p>From: #{ref}</p>")
    response.finish
  end

  def stdout_direct(params)
    val = params[:val]
    # ruleid: vygl.ruby.ruby-stdlib.reflected-xss
    STDOUT.print("<b>#{val}</b>")
  end

  def stdout_write(params)
    val = params[:val]
    # ruleid: vygl.ruby.ruby-stdlib.reflected-xss
    $stdout.write("<span>#{val}</span>")
  end

  def response_append(params)
    val = params[:val]
    response = Rack::Response.new
    # ruleid: vygl.ruby.ruby-stdlib.reflected-xss
    response.write("<i>#{val}</i>")
    response.finish
  end

  def body_assign(params)
    val = params[:val]
    response = Rack::Response.new
    # ruleid: vygl.ruby.ruby-stdlib.reflected-xss
    response.body = ["<u>#{val}</u>"]
    response.finish
  end

  def erb_result(params)
    name = params[:name]
    require "erb"
    # ruleid: vygl.ruby.ruby-stdlib.reflected-xss
    ERB.new("<h1>#{name}</h1>").result(binding)
  end

  def cgi_dig(cgi)
    msg = cgi.params["msg"]
    # ruleid: vygl.ruby.ruby-stdlib.reflected-xss
    $stdout.puts("<p>#{msg}</p>")
  end

  def bare_print(params)
    val = params[:val]
    # ruleid: vygl.ruby.ruby-stdlib.reflected-xss
    print("<div>#{val}</div>")
  end

  def cookie_reflected(env)
    request = Rack::Request.new(env)
    val = request.cookies["sid"]
    response = Rack::Response.new
    # ruleid: vygl.ruby.ruby-stdlib.reflected-xss
    response.write("<p>#{val}</p>")
    response.finish
  end

  # Safe: value HTML-escaped before being written to the body.
  def safe_escape(params)
    name = CGI.escapeHTML(params[:name])
    response = Rack::Response.new
    # ok: vygl.ruby.ruby-stdlib.reflected-xss
    response.write("<h1>Hello #{name}</h1>")
    response.finish
  end

  # Safe: ERB::Util escape
  def safe_erb_util(params)
    q = ERB::Util.html_escape(params[:q])
    # ok: vygl.ruby.ruby-stdlib.reflected-xss
    [200, { "Content-Type" => "text/html" }, ["<p>#{q}</p>"]]
  end

  # Safe: static content, no user input.
  def safe_static
    response = Rack::Response.new
    # ok: vygl.ruby.ruby-stdlib.reflected-xss
    response.write("<h1>Welcome</h1>")
    response.finish
  end
end
