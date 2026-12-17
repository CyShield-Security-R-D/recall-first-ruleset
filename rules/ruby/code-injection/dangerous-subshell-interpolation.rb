class RepoInspector
  GIT_BIN = "/usr/bin/git"

  def initialize(checkout_dir)
    @checkout_dir = checkout_dir
  end

  def commits_by(author_email)
    # ruleid: vygl.ruby.code-injection.dangerous-subshell-interpolation
    `git -C #{@checkout_dir} log --author=#{author_email} --oneline`
  end

  def blob_size(revision)
    # ruleid: vygl.ruby.code-injection.dangerous-subshell-interpolation
    bytes = %x(git cat-file -s #{revision})
    bytes.to_i
  end

  def tag_exists?(label)
    # ruleid: vygl.ruby.code-injection.dangerous-subshell-interpolation
    listing = %x{git tag --list #{label.strip}}
    !listing.empty?
  end

  def version
    # ok: vygl.ruby.code-injection.dangerous-subshell-interpolation
    `git --version`.chomp
  end

  def toolchain_version
    # ok: vygl.ruby.code-injection.dangerous-subshell-interpolation
    `#{GIT_BIN} --version`.chomp
  end

  def disk_usage
    # ok: vygl.ruby.code-injection.dangerous-subshell-interpolation
    %x(du -sh /srv/repositories)
  end

  def branch_tip(branch_name)
    # ok: vygl.ruby.code-injection.dangerous-subshell-interpolation
    out, _status = Open3.capture2("git", "rev-parse", "refs/heads/#{branch_name}")
    out
  end
end
