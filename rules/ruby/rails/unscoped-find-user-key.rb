class PrescriptionsController < ApplicationController
  def show
    # ruleid: vygl.ruby.rails.unscoped-find-user-key
    @prescription = Prescription.find(params[:id])
  end

  def refill
    # ruleid: vygl.ruby.rails.unscoped-find-user-key
    script = Pharmacy::Prescription.find_by_id!(params.fetch(:prescription_id))
    script.request_refill!
  end

  def print_label
    # ruleid: vygl.ruby.rails.unscoped-find-user-key
    label = DispenseLabel.find_by_id(params[:label_id])
    send_data label.to_pdf
  end

  def mine
    # ok: vygl.ruby.rails.unscoped-find-user-key
    @prescription = current_patient.prescriptions.find(params[:id])
  end

  def patient_card
    # ok: vygl.ruby.rails.unscoped-find-user-key
    @patient = Patient.find(session[:patient_id])
  end

  def by_token
    # ok: vygl.ruby.rails.unscoped-find-user-key
    @prescription = Prescription.where(clinic: current_clinic).find_by!(pickup_code: params[:code])
  end
end
