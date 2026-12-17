class WizardController < ApplicationController
  def show_step
    # ruleid: vygl.ruby.rails.session-user-controlled-key
    @draft = session[params[:step_name]]
    render :step
  end

  def review_step
    slot = params.fetch(:slot)
    # ruleid: vygl.ruby.rails.session-user-controlled-key
    answers = session[slot]
    render json: answers
  end

  def step_done
    # ruleid: vygl.ruby.rails.session-user-controlled-key
    finished = session["wizard_#{request.params[:step_name]}"].present?
    head(finished ? :ok : :not_found)
  end

  def current_draft
    # ok: vygl.ruby.rails.session-user-controlled-key
    @draft = session[:wizard_draft]
    render :step
  end

  def start
    # ok: vygl.ruby.rails.session-user-controlled-key
    session[:wizard_started_at] = Time.current.to_i
    redirect_to wizard_step_path(params[:step_name])
  end

  def owner
    # ok: vygl.ruby.rails.session-user-controlled-key
    @owner = Member.find(session[:member_id])
  end
end
