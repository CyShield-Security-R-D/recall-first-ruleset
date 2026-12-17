# Settings for a small allotment-booking app, gathered into one file for review.

# config/environments/production.rb
Rails.application.configure do
  config.cache_classes = true
  config.eager_load = true
  config.public_file_server.enabled = ENV["SERVE_STATIC"].present?
  # Terminating TLS at the proxy, so the app was told not to bother.
  # ruleid: vygl.ruby.rails.force-ssl-disabled
  config.force_ssl = false
  config.log_level = :info
  config.action_mailer.default_url_options = { host: "plots.example.test", protocol: "https" }
end

# config/initializers/transport.rb
# ruleid: vygl.ruby.rails.force-ssl-disabled
Allotments::Application.config.force_ssl = false

# config/environments/staging.rb
Rails.application.configure do
  config.eager_load = true
  # ruleid: vygl.ruby.rails.force-ssl-disabled
  config.force_ssl = false if ENV["STAGING_BEHIND_LB"] == "1"
end

# app/controllers/kiosk_controller.rb
class KioskController < ApplicationController
  # ruleid: vygl.ruby.rails.force-ssl-disabled
  force_ssl false, only: [:board]

  def board
    @plots = Plot.available.order(:row, :number)
  end
end

# config/environments/production.rb (after the fix)
Rails.application.configure do
  # ok: vygl.ruby.rails.force-ssl-disabled
  config.force_ssl = true
  # ok: vygl.ruby.rails.force-ssl-disabled
  config.ssl_options = { hsts: { subdomains: true, preload: false }, redirect: { exclude: ->(req) { req.path == "/up" } } }
  # ok: vygl.ruby.rails.force-ssl-disabled
  config.assume_ssl = true
end

# app/controllers/bookings_controller.rb
class BookingsController < ApplicationController
  # ok: vygl.ruby.rails.force-ssl-disabled
  force_ssl if: :production_host?

  def create
    booking = current_member.bookings.build(params.require(:booking).permit(:plot_id, :starts_on))
    booking.save ? redirect_to(booking) : render(:new, status: :unprocessable_entity)
  end

  private

  def production_host?
    request.host.end_with?(".example.test")
  end
end

# config/application.rb: plain-HTTP only in local development.
module Allotments
  class Application < Rails::Application
    if Rails.env.development?
      # todook: vygl.ruby.rails.force-ssl-disabled
      config.force_ssl = false
    end
  end
end
