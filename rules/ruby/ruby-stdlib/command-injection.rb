# Command injection via Ruby stdlib process-spawning APIs.
require "open3"
require "pty"
require "open-uri"

class CommandRunner
  def ping(params)
    host = params[:host]
    # ruleid: vygl.ruby.ruby-stdlib.command-injection
    system("ping -c 1 #{host}")
  end

  def exec_cmd(params)
    cmd = params[:cmd]
    # ruleid: vygl.ruby.ruby-stdlib.command-injection
    exec("sh -c #{cmd}")
  end

  def spawn_cmd(params)
    arg = params[:arg]
    # ruleid: vygl.ruby.ruby-stdlib.command-injection
    spawn("ls #{arg}")
  end

  def process_spawn(params)
    arg = params[:arg]
    # ruleid: vygl.ruby.ruby-stdlib.command-injection
    Process.spawn("head #{arg}")
  end

  def kernel_spawn(params)
    arg = params[:arg]
    # ruleid: vygl.ruby.ruby-stdlib.command-injection
    Kernel.spawn("echo #{arg}")
  end

  def backtick(params)
    name = params[:name]
    # ruleid: vygl.ruby.ruby-stdlib.command-injection
    output = `whois #{name}`
    output
  end

  def percent_x(params)
    target = params.fetch(:target)
    # ruleid: vygl.ruby.ruby-stdlib.command-injection
    %x(nmap #{target})
  end

  def popen(params)
    file = params[:file]
    # ruleid: vygl.ruby.ruby-stdlib.command-injection
    IO.popen("cat #{file}") { |io| io.read }
  end

  def open3_capture(params)
    arg = params[:arg]
    # ruleid: vygl.ruby.ruby-stdlib.command-injection
    stdout, status = Open3.capture2("ls #{arg}")
    stdout
  end

  def open3_pipeline(params)
    arg = params[:arg]
    # ruleid: vygl.ruby.ruby-stdlib.command-injection
    Open3.pipeline("grep foo #{arg}", "wc -l")
  end

  def pty_spawn(params)
    arg = params[:arg]
    # ruleid: vygl.ruby.ruby-stdlib.command-injection
    PTY.spawn("bash -c #{arg}")
  end

  def kernel_open(params)
    arg = params[:arg]
    # ruleid: vygl.ruby.ruby-stdlib.command-injection
    open("| cat #{arg}").read
  end

  def uri_open(params)
    arg = params[:arg]
    # ruleid: vygl.ruby.ruby-stdlib.command-injection
    URI.open("| ls #{arg}")
  end

  def io_read_pipe(params)
    arg = params[:arg]
    # ruleid: vygl.ruby.ruby-stdlib.command-injection
    IO.read("| cat #{arg}")
  end

  def file_foreach_pipe(params)
    arg = params[:arg]
    # ruleid: vygl.ruby.ruby-stdlib.command-injection
    File.foreach("| grep #{arg} /etc/passwd") { |l| puts l }
  end

  def from_env
    path = ENV["USER_PATH"]
    # ruleid: vygl.ruby.ruby-stdlib.command-injection
    exec("du -sh #{path}")
  end

  def from_argv
    dir = ARGV[0]
    # ruleid: vygl.ruby.ruby-stdlib.command-injection
    Open3.popen3("find #{dir} -name '*.rb'")
  end

  def from_stdin
    line = $stdin.gets
    # ruleid: vygl.ruby.ruby-stdlib.command-injection
    system("echo #{line}")
  end

  # Safe: array form spawns no shell; arguments are passed literally.
  def safe_array(params)
    host = params[:host]
    # ok: vygl.ruby.ruby-stdlib.command-injection
    system("ping", "-c", "1", host)
  end

  # Safe: constant command, no interpolation.
  def safe_constant
    # ok: vygl.ruby.ruby-stdlib.command-injection
    system("uptime")
  end
end
