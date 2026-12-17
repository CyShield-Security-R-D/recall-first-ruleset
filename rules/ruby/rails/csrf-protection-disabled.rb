class ApiController < ApplicationController
  # ruleid: vygl.ruby.rails.csrf-protection-disabled
  skip_before_action :verify_authenticity_token

  def create
    head :ok
  end
end

class WebhooksController < ApplicationController
  # ruleid: vygl.ruby.rails.csrf-protection-disabled
  skip_before_action :verify_authenticity_token, only: [:receive]

  def receive
    head :ok
  end
end

class LegacyController < ApplicationController
  # ruleid: vygl.ruby.rails.csrf-protection-disabled
  protect_from_forgery with: :null_session
end

class ModernApiController < ActionController::API
  # ruleid: vygl.ruby.rails.csrf-protection-disabled
  skip_forgery_protection
end

class SecureController < ApplicationController
  # ok: vygl.ruby.rails.csrf-protection-disabled
  protect_from_forgery with: :exception

  def update
    head :ok
  end
end
