require "sinatra"
require "open3"
require "pty"
require "open-uri"

get "/ping" do
  host = params[:host]
  # ruleid: vygl.ruby.sinatra.command-injection
  system("ping -c 1 #{host}")
end

get "/run" do
  cmd = params[:cmd]
  # ruleid: vygl.ruby.sinatra.command-injection
  exec("/bin/sh -c " + cmd)
end

get "/spawn" do
  arg = params[:arg]
  # ruleid: vygl.ruby.sinatra.command-injection
  spawn("ls #{arg}")
end

get "/kernel_spawn" do
  arg = params[:arg]
  # ruleid: vygl.ruby.sinatra.command-injection
  Kernel.spawn("echo #{arg}")
end

get "/process_spawn" do
  arg = params[:arg]
  # ruleid: vygl.ruby.sinatra.command-injection
  Process.spawn("head #{arg}")
end

get "/backtick" do
  name = params[:name]
  # ruleid: vygl.ruby.sinatra.command-injection
  output = `whoami #{name}`
  output
end

get "/percent_x" do
  arg = params[:arg]
  # ruleid: vygl.ruby.sinatra.command-injection
  %x(ls #{arg})
end

get "/popen" do
  target = request.params["t"]
  # ruleid: vygl.ruby.sinatra.command-injection
  IO.popen("traceroute #{target}")
end

get "/open3_capture2" do
  f = params[:file]
  # ruleid: vygl.ruby.sinatra.command-injection
  Open3.capture2("cat #{f}")
end

get "/open3_popen3" do
  f = params[:file]
  # ruleid: vygl.ruby.sinatra.command-injection
  Open3.popen3("find #{f}")
end

get "/open3_pipeline" do
  f = params[:file]
  # ruleid: vygl.ruby.sinatra.command-injection
  Open3.pipeline("grep foo #{f}", "wc -l")
end

get "/pty_spawn" do
  arg = params[:arg]
  # ruleid: vygl.ruby.sinatra.command-injection
  PTY.spawn("bash -c #{arg}")
end

get "/kernel_open" do
  arg = params[:arg]
  # ruleid: vygl.ruby.sinatra.command-injection
  open("| cat #{arg}").read
end

get "/uri_open" do
  arg = params[:arg]
  # ruleid: vygl.ruby.sinatra.command-injection
  URI.open("| ls #{arg}")
end

get "/io_read_pipe" do
  arg = params[:arg]
  # ruleid: vygl.ruby.sinatra.command-injection
  IO.read("| cat #{arg}")
end

get "/file_foreach_pipe" do
  arg = params[:arg]
  # ruleid: vygl.ruby.sinatra.command-injection
  File.foreach("| grep #{arg} /etc/passwd") { |l| puts l }
end

# --- Alternate Sinatra sources ---

get "/from_cookie" do
  name = cookies[:name]
  # ruleid: vygl.ruby.sinatra.command-injection
  system("id #{name}")
end

get "/from_session" do
  name = session[:name]
  # ruleid: vygl.ruby.sinatra.command-injection
  exec("id #{name}")
end

get "/from_request_env" do
  ua = request.env["HTTP_USER_AGENT"]
  # ruleid: vygl.ruby.sinatra.command-injection
  system("logger #{ua}")
end

get "/from_request_body" do
  data = request.body.read
  # ruleid: vygl.ruby.sinatra.command-injection
  Open3.capture2("process #{data}")
end

# --- Safe variants ---

get "/safe_args" do
  host = params[:host]
  # ok: vygl.ruby.sinatra.command-injection
  system("ping", "-c", "1", host)
end

get "/safe_const" do
  # ok: vygl.ruby.sinatra.command-injection
  system("uptime")
end
