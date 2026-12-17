require "sinatra"
require "cgi"

# ── Direct string interpolation returned from route block ──────────────────

get "/hello" do
  name = params[:name]
  # ruleid: vygl.ruby.sinatra.reflected-xss
  "<h1>Hello #{name}</h1>"
end

get "/search" do
  q = params[:q]
  # ruleid: vygl.ruby.sinatra.reflected-xss
  "<div class='results'>You searched for #{q}</div>"
end

get "/profile" do
  bio = request.params["bio"]
  # ruleid: vygl.ruby.sinatra.reflected-xss
  "<p>#{bio}</p>"
end

get "/referer" do
  ref = request.referer
  # ruleid: vygl.ruby.sinatra.reflected-xss
  "<p>You came from #{ref}</p>"
end

get "/ua" do
  ua = request.user_agent
  # ruleid: vygl.ruby.sinatra.reflected-xss
  "<p>Browser: #{ua}</p>"
end

get "/cookie" do
  val = cookies[:session_id]
  # ruleid: vygl.ruby.sinatra.reflected-xss
  "<p>Session: #{val}</p>"
end

# ── Inline erb ──────────────────────────────────────────────────────────────

get "/inline_erb" do
  msg = params[:msg]
  # ruleid: vygl.ruby.sinatra.reflected-xss
  erb("<span>#{msg}</span>")
end

get "/inline_erb_concat" do
  msg = params[:msg]
  # ruleid: vygl.ruby.sinatra.reflected-xss
  erb("<p>" + msg + "</p>")
end

# ── Inline haml ─────────────────────────────────────────────────────────────

get "/inline_haml" do
  msg = params[:msg]
  # ruleid: vygl.ruby.sinatra.reflected-xss
  haml("%p #{msg}")
end

# ── halt with tainted body ──────────────────────────────────────────────────

get "/halt_xss" do
  val = params[:val]
  # ruleid: vygl.ruby.sinatra.reflected-xss
  halt 200, "<b>#{val}</b>"
end

# ── Inline slim / liquid / builder / markaby ─────────────────────────────────

get "/inline_slim" do
  msg = params[:msg]
  # ruleid: vygl.ruby.sinatra.reflected-xss
  slim("p #{msg}")
end

get "/inline_liquid" do
  msg = params[:msg]
  # ruleid: vygl.ruby.sinatra.reflected-xss
  liquid("<p>#{msg}</p>")
end

get "/inline_markaby" do
  msg = params[:msg]
  # ruleid: vygl.ruby.sinatra.reflected-xss
  markaby("<p>#{msg}</p>")
end

# ── body / write sinks ───────────────────────────────────────────────────────

get "/body_sink" do
  msg = params[:msg]
  # ruleid: vygl.ruby.sinatra.reflected-xss
  body("<div>#{msg}</div>")
end

# ── new sources: dig / query_string / env header ─────────────────────────────

get "/dig" do
  msg = params.dig(:profile, :bio)
  # ruleid: vygl.ruby.sinatra.reflected-xss
  "<p>#{msg}</p>"
end

get "/qs" do
  qs = request.query_string
  # ruleid: vygl.ruby.sinatra.reflected-xss
  "<p>Query: #{qs}</p>"
end

get "/forwarded" do
  fwd = env["HTTP_X_FORWARDED_FOR"]
  # ruleid: vygl.ruby.sinatra.reflected-xss
  "<p>IP: #{fwd}</p>"
end

# ── Safe: escaped before use ───────────────────────────────────────────────

get "/safe_escaped" do
  name = params[:name]
  safe = Rack::Utils.escape_html(name)
  # ok: vygl.ruby.sinatra.reflected-xss
  "<h1>Hello #{safe}</h1>"
end

get "/safe_cgi" do
  q = params[:q]
  # ok: vygl.ruby.sinatra.reflected-xss
  "<div>#{CGI.escapeHTML(q)}</div>"
end

get "/safe_static" do
  # ok: vygl.ruby.sinatra.reflected-xss
  "<h1>Welcome</h1>"
end

get "/safe_template" do
  # ok: vygl.ruby.sinatra.reflected-xss
  erb :profile, locals: { name: params[:name] }
end

# ── Safe: interpolation that is NOT a route-block response (helper / log /
#    cache key). The old bare "...#{...}..." sink used to false-positive here. ──

def log_search(params)
  q = params[:q]
  # ok: vygl.ruby.sinatra.reflected-xss
  logger.info("search query: #{q}")
end

def cache_key_for(params)
  id = params[:id]
  # ok: vygl.ruby.sinatra.reflected-xss
  "user:profile:#{id}"
end

# ── String#encode is charset transcoding, NOT HTML escaping — removing it as a
#    sanitizer recovers this true positive. ──

get "/encoded" do
  q = params[:q]
  transcoded = q.encode("UTF-8")
  # ruleid: vygl.ruby.sinatra.reflected-xss
  "<p>#{transcoded}</p>"
end
