class SubscriptionsController < ApplicationController
  def cancel
    # ruleid: vygl.ruby.rails.http-verb-confusion
    if request.get?
      @plan = current_account.plan
      render :confirm_cancel
    else
      current_account.subscription.cancel!
      redirect_to billing_path
    end
  end

  def upgrade
    # ruleid: vygl.ruby.rails.http-verb-confusion
    if request.post?
      current_account.subscription.upgrade!(tier_param)
      head :no_content
    else
      render :pricing_table
    end
  end

  def pause
    # ok: vygl.ruby.rails.http-verb-confusion
    if request.get?
      render :confirm_pause
    elsif request.post?
      current_account.subscription.pause!
      redirect_to billing_path
    end
  end

  def preview
    # ok: vygl.ruby.rails.http-verb-confusion
    if request.get?
      @quote = Quote.for(current_account)
    end
    render :preview
  end

  def resume
    # ok: vygl.ruby.rails.http-verb-confusion
    if current_account.paused?
      current_account.subscription.resume!
    else
      flash[:notice] = "Nothing to resume"
    end
  end
end
