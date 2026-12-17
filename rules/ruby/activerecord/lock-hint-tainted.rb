class LockController < ApplicationController
  def held
    mode = params[:mode]
    # ruleid: vygl.ruby.activerecord.lock-hint-tainted
    User.lock("FOR UPDATE #{mode}").first
  end

  def hinted
    # ruleid: vygl.ruby.activerecord.lock-hint-tainted
    User.optimizer_hints("MAX_EXECUTION_TIME(#{params[:ms]})")
  end

  def lock_concat
    # ruleid: vygl.ruby.activerecord.lock-hint-tainted
    User.lock("LOCK IN SHARE MODE " + params[:extra])
  end

  def annotated
    # ruleid: vygl.ruby.activerecord.lock-hint-tainted
    User.annotate("origin=#{params[:src]}")
  end

  # ok: vygl.ruby.activerecord.lock-hint-tainted
  def safe_lock
    User.lock("FOR UPDATE").first
  end

  # ok: vygl.ruby.activerecord.lock-hint-tainted
  def safe_bool_lock
    User.lock(true).first
  end
end
