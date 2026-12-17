class AccountController < ApplicationController
  def taken
    email = params[:email]
    # ruleid: vygl.ruby.activerecord.exists-string-interpolation
    User.exists?("email = '#{email}'")
  end

  def check_token
    # ruleid: vygl.ruby.activerecord.exists-string-interpolation
    Session.exists?("token = '" + params[:token] + "'")
  end

  def lookup
    handle = params[:handle]
    # ruleid: vygl.ruby.activerecord.exists-string-interpolation
    User.exists?("handle = '#{handle}' AND active = true")
  end

  def via_format
    # ruleid: vygl.ruby.activerecord.exists-string-interpolation
    User.exists?("email = '%s'" % params[:email])
  end

  def via_bare_var
    cond = "email = '#{params[:email]}'"
    # ruleid: vygl.ruby.activerecord.exists-string-interpolation
    User.exists?(cond)
  end

  # ok: vygl.ruby.activerecord.exists-string-interpolation
  def safe_hash
    User.exists?(email: params[:email])
  end

  # ok: vygl.ruby.activerecord.exists-string-interpolation
  def safe_id
    User.exists?(params[:id].to_i)
  end

  # ok: vygl.ruby.activerecord.exists-string-interpolation
  def safe_where
    User.where(email: params[:email]).exists?
  end
end
