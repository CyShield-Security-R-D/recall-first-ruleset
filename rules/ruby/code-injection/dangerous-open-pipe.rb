require "json"

class ReportLoader
  CACHE_ROOT = "/var/cache/reports".freeze

  def initialize(tenant)
    @tenant = tenant
  end

  def monthly(period)
    # ruleid: vygl.ruby.code-injection.dangerous-open-pipe
    handle = open("#{CACHE_ROOT}/#{@tenant}/#{period}.json")
    JSON.parse(handle.read)
  end

  def raw_export(basename)
    # ruleid: vygl.ruby.code-injection.dangerous-open-pipe
    Kernel.open(CACHE_ROOT + "/" + basename, "rb") { |io| io.read }
  end

  def summary(slug)
    # ruleid: vygl.ruby.code-injection.dangerous-open-pipe
    IO.read(format("%s/summaries/%s.txt", CACHE_ROOT, slug))
  end

  def digest_for(ident)
    # ruleid: vygl.ruby.code-injection.dangerous-open-pipe
    IO.read("/srv/digests/%s.sha" % ident)
  end

  def defaults
    # ok: vygl.ruby.code-injection.dangerous-open-pipe
    open("/etc/reports/defaults.json") { |io| JSON.parse(io.read) }
  end

  def archived(period)
    # ok: vygl.ruby.code-injection.dangerous-open-pipe
    File.open("#{CACHE_ROOT}/archive/#{period}.json") { |io| io.read }
  end

  def banner
    # ok: vygl.ruby.code-injection.dangerous-open-pipe
    IO.read("/etc/reports/banner.txt")
  end

  def template(layout)
    # ok: vygl.ruby.code-injection.dangerous-open-pipe
    File.read(File.join(CACHE_ROOT, "layouts", layout))
  end
end
