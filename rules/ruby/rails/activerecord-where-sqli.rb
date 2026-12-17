class UsersController < ApplicationController
  def search
    name = params[:name]
    # ruleid: vygl.ruby.rails.activerecord-where-sqli
    User.where("name = '#{name}'")
  end

  def by_email
    # ruleid: vygl.ruby.rails.activerecord-where-sqli
    User.where("email = '#{params[:email]}'").first
  end

  def chained
    role = params[:role]
    # ruleid: vygl.ruby.rails.activerecord-where-sqli
    User.where(active: true).where("role = '#{role}'")
  end

  def grouped
    min = params[:min]
    # ruleid: vygl.ruby.rails.activerecord-where-sqli
    User.group(:role).having("count(*) > #{min}")
  end

  def safe_placeholder
    name = params[:name]
    # ok: vygl.ruby.rails.activerecord-where-sqli
    User.where("name = ?", name)
  end

  def safe_hash
    # ok: vygl.ruby.rails.activerecord-where-sqli
    User.where(name: params[:name])
  end

  def safe_constant
    # ok: vygl.ruby.rails.activerecord-where-sqli
    User.where("active = true")
  end
end
