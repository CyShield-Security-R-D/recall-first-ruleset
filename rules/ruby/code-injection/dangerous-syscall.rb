class TraceWriter
  SYS_WRITE = 1
  SYS_GETPID = 39

  def emit(fd, line)
    # ruleid: vygl.ruby.code-injection.dangerous-syscall
    syscall(SYS_WRITE, fd, line, line.bytesize)
  end

  def current_pid
    # ruleid: vygl.ruby.code-injection.dangerous-syscall
    Kernel.syscall(SYS_GETPID)
  end

  def raw(number, *operands)
    # ruleid: vygl.ruby.code-injection.dangerous-syscall
    Kernel::syscall(number, *operands)
  end

  def emit_portable(stream, line)
    # ok: vygl.ruby.code-injection.dangerous-syscall
    stream.write(line)
  end

  def portable_pid
    # ok: vygl.ruby.code-injection.dangerous-syscall
    Process.pid
  end

  def via_tracer(tracer, number)
    # ok: vygl.ruby.code-injection.dangerous-syscall
    tracer.syscall(number)
  end

  def describe
    # ok: vygl.ruby.code-injection.dangerous-syscall
    puts "syscall(2) is not used by the portable path"
  end
end
