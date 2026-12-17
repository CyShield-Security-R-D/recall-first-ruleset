class BulkController < ApplicationController
  def deactivate
    role = params[:role]
    # ruleid: vygl.ruby.activerecord.persistence-write-tainted
    User.update_all("active = false WHERE role = '#{role}'")
  end

  def purge
    # ruleid: vygl.ruby.activerecord.persistence-write-tainted
    Log.delete_all("host = '#{params[:host]}'")
  end

  def update_concat
    # ruleid: vygl.ruby.activerecord.persistence-write-tainted
    User.update_all("name = '" + params[:name] + "'")
  end

  def delete_by_string
    # ruleid: vygl.ruby.activerecord.persistence-write-tainted
    User.delete_by("email = '#{params[:email]}'")
  end

  def destroy_by_string
    # ruleid: vygl.ruby.activerecord.persistence-write-tainted
    User.destroy_by("token = '#{params[:token]}'")
  end

  def delete_all_format
    # ruleid: vygl.ruby.activerecord.persistence-write-tainted
    Log.delete_all("level = '%s'" % params[:level])
  end

  # ok: vygl.ruby.activerecord.persistence-write-tainted
  def safe_hash
    User.delete_by(email: params[:email])
  end

  # ok: vygl.ruby.activerecord.persistence-write-tainted
  def safe_bind
    User.update_all(["state = ?", params[:state]])
  end
end
