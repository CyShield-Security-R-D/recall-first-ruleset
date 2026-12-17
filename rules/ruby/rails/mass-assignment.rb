class AccountsController < ApplicationController
  def create
    # ruleid: vygl.ruby.rails.mass-assignment
    user = User.new(params[:user])
    user.save
  end

  def create_bang
    # ruleid: vygl.ruby.rails.mass-assignment
    User.create!(params[:user])
  end

  def update
    user = User.find(params[:id])
    # ruleid: vygl.ruby.rails.mass-assignment
    user.update(params[:user])
  end

  def permit_all
    # ruleid: vygl.ruby.rails.mass-assignment
    attrs = params.require(:user).permit!
    User.create(attrs)
  end

  def assign
    user = User.find(params[:id])
    # ruleid: vygl.ruby.rails.mass-assignment
    user.assign_attributes(params[:user])
  end

  def safe_strong_params
    # ok: vygl.ruby.rails.mass-assignment
    attrs = params.require(:user).permit(:name, :email)
    User.create(attrs)
  end

  private

  def user_params
    # ok: vygl.ruby.rails.mass-assignment
    params.require(:user).permit(:name, :email)
  end
end
