class UsersController < ApplicationController
  def search
    name = params[:name]
    # ruleid: vygl.ruby.activerecord.where-string-interpolation
    User.where("name = '#{name}'")
  end

  def by_email
    # ruleid: vygl.ruby.activerecord.where-string-interpolation
    User.where("email = '#{params[:email]}'")
  end

  def by_role
    role = params.fetch(:role)
    # ruleid: vygl.ruby.activerecord.where-string-interpolation
    User.where("role = '#{role}' AND active = true")
  end

  def from_cookie
    token = cookies[:session_token]
    # ruleid: vygl.ruby.activerecord.where-string-interpolation
    User.where("token = '#{token}'").first
  end

  def via_rewhere
    # ruleid: vygl.ruby.activerecord.where-string-interpolation
    User.all.rewhere("name = '#{params[:name]}'")
  end

  def via_find_by
    # ruleid: vygl.ruby.activerecord.where-string-interpolation
    User.find_by("email = '#{params[:email]}'")
  end

  def via_find_by_bang
    # ruleid: vygl.ruby.activerecord.where-string-interpolation
    User.find_by!("login = '#{params[:login]}'")
  end

  def via_where_not
    # ruleid: vygl.ruby.activerecord.where-string-interpolation
    User.where.not("role = '#{params[:role]}'")
  end

  def from_request_post
    # ruleid: vygl.ruby.activerecord.where-string-interpolation
    User.where("name = '#{request.POST[:name]}'")
  end

  # ok: vygl.ruby.activerecord.where-string-interpolation
  def safe_placeholder
    User.where("name = ?", params[:name])
  end

  # ok: vygl.ruby.activerecord.where-string-interpolation
  def safe_hash
    User.where(name: params[:name])
  end

  # ok: vygl.ruby.activerecord.where-string-interpolation
  def safe_named
    User.where("name = :name", name: params[:name])
  end

  # ok: vygl.ruby.activerecord.where-string-interpolation
  def safe_constant
    User.where("active = #{true}")
  end
end
