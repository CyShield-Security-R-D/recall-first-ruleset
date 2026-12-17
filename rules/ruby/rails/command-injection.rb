require "open3"
require "pty"

class OpsController < ApplicationController
  # --- system / exec / spawn variants ---

  def ping
    host = params[:host]
    # ruleid: vygl.ruby.rails.command-injection
    system("ping -c 1 #{host}")
  end

  def exec_cmd
    cmd = params[:cmd]
    # ruleid: vygl.ruby.rails.command-injection
    exec("sh -c #{cmd}")
  end

  def spawn_cmd
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    spawn("ls #{arg}")
  end

  def kernel_system
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    Kernel.system("df #{arg}")
  end

  def kernel_exec
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    Kernel.exec("cat #{arg}")
  end

  def kernel_spawn
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    Kernel.spawn("echo #{arg}")
  end

  def process_exec
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    Process.exec("wc #{arg}")
  end

  def process_spawn
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    Process.spawn("head #{arg}")
  end

  def process_fork
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    Process.fork { exec("tail #{arg}") }
  end

  # --- backtick / %x ---

  def backtick
    file = params[:file]
    # ruleid: vygl.ruby.rails.command-injection
    output = `cat #{file}`
    render plain: output
  end

  def percent_x
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    %x(ls #{arg})
  end

  # --- IO.popen ---

  def popen_cmd
    name = params[:name]
    # ruleid: vygl.ruby.rails.command-injection
    IO.popen("grep #{name} /etc/passwd")
  end

  # --- Open3 complete family ---

  def open3_capture2
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    Open3.capture2("ls #{arg}")
  end

  def open3_capture2e
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    Open3.capture2e("stat #{arg}")
  end

  def open3_capture3
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    Open3.capture3("file #{arg}")
  end

  def open3_popen2
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    Open3.popen2("wc #{arg}")
  end

  def open3_popen2e
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    Open3.popen2e("du #{arg}")
  end

  def open3_popen3
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    Open3.popen3("find #{arg}")
  end

  def open3_pipeline
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    Open3.pipeline("grep foo #{arg}", "wc -l")
  end

  def open3_pipeline_r
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    Open3.pipeline_r("cat #{arg}", "sort")
  end

  def open3_pipeline_w
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    Open3.pipeline_w("tee #{arg}")
  end

  def open3_pipeline_rw
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    Open3.pipeline_rw("tr a-z A-Z #{arg}")
  end

  def open3_pipeline_start
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    Open3.pipeline_start("sleep #{arg}")
  end

  # --- IO class pipe-prefix sinks ---

  def io_read
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    IO.read("| cat #{arg}")
  end

  def io_readlines
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    IO.readlines("| ls #{arg}")
  end

  def io_foreach
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    IO.foreach("| grep #{arg} /etc/passwd") { |l| puts l }
  end

  def io_binread
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    IO.binread("| xxd #{arg}")
  end

  def io_write
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    IO.write("| tee #{arg}", "data")
  end

  def io_binwrite
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    IO.binwrite("| tee #{arg}", "data")
  end

  # --- open / URI.open / File.* pipe-prefix sinks ---

  def kernel_open
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    open("| cat #{arg}").read
  end

  def uri_open
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    URI.open("| ls #{arg}")
  end

  def file_read_pipe
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    File.read("| cat #{arg}")
  end

  def file_foreach_pipe
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    File.foreach("| grep #{arg} /etc/passwd") { |l| puts l }
  end

  # --- PTY ---

  def pty_spawn
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    PTY.spawn("bash -c #{arg}")
  end

  def pty_getpty
    arg = params[:arg]
    # ruleid: vygl.ruby.rails.command-injection
    PTY.getpty("bash -c #{arg}")
  end

  # --- Extra source variants ---

  def from_cookie
    name = cookies[:name]
    # ruleid: vygl.ruby.rails.command-injection
    system("id #{name}")
  end

  def from_env_header
    ua = request.headers["X-Custom-Header"]
    # ruleid: vygl.ruby.rails.command-injection
    exec("logger #{ua}")
  end

  def from_request_body
    data = request.body.read
    # ruleid: vygl.ruby.rails.command-injection
    system("process #{data}")
  end

  def from_json
    body = JSON.parse(request.body.read)
    arg = body["cmd"]
    # ruleid: vygl.ruby.rails.command-injection
    spawn("run #{arg}")
  end

  def from_session
    arg = session[:cmd]
    # ruleid: vygl.ruby.rails.command-injection
    system("run #{arg}")
  end

  def from_query_parameters
    arg = request.query_parameters[:q]
    # ruleid: vygl.ruby.rails.command-injection
    Open3.capture3("grep #{arg}")
  end

  def from_user_agent
    ua = request.user_agent
    # ruleid: vygl.ruby.rails.command-injection
    `logger #{ua}`
  end

  # --- Safe variants (no user-controlled data reaches a sink) ---

  def safe_static
    # ok: vygl.ruby.rails.command-injection
    system("uptime")
  end

  def safe_static_exec
    # ok: vygl.ruby.rails.command-injection
    exec("date")
  end

  def safe_open3_static
    # ok: vygl.ruby.rails.command-injection
    Open3.capture2("hostname")
  end
end
