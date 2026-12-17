require "open3"

module LogShipping
  ARCHIVER = ["gzip", "-9"].freeze

  def self.compress_matching(needle, logfile)
    # ruleid: vygl.ruby.code-injection.dangerous-open3-pipeline
    Open3.pipeline("grep #{needle} #{logfile}", "gzip -9", out: "/tmp/matches.gz")
  end

  def self.tail_host(hostname)
    # ruleid: vygl.ruby.code-injection.dangerous-open3-pipeline
    last, threads = Open3.pipeline_r("journalctl -u " + hostname, "tail -n 200")
    last.read
  end

  def self.count_field(column)
    # ruleid: vygl.ruby.code-injection.dangerous-open3-pipeline
    Open3.pipeline_w(["cut", "-f#{column}"], "sort", "uniq -c")
  end

  def self.rotate(prefix)
    # ruleid: vygl.ruby.code-injection.dangerous-open3-pipeline
    Open3::pipeline_start("find /var/log -name '%s*'" % prefix, "xargs rm")
  end

  def self.sample(rows)
    # ruleid: vygl.ruby.code-injection.dangerous-open3-pipeline
    Open3.pipeline_rw(format("head -n %d", rows), "shuf")
  end

  def self.nightly_summary
    # ok: vygl.ruby.code-injection.dangerous-open3-pipeline
    Open3.pipeline("cat /var/log/app/current.log", "sort", "uniq -c")
  end

  def self.ship(printer_queue)
    # ok: vygl.ruby.code-injection.dangerous-open3-pipeline
    Open3.pipeline(["pr", "-l", "66"], ["lpr", "-P", printer_queue])
  end

  def self.archive_stream
    # ok: vygl.ruby.code-injection.dangerous-open3-pipeline
    Open3.pipeline_w(ARCHIVER, ["tee", "/var/backups/app.log.gz"])
  end

  def self.capture(tool, target)
    # ok: vygl.ruby.code-injection.dangerous-open3-pipeline
    Open3.capture2("#{tool} --check", target)
  end
end
