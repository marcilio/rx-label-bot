# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

resource "google_data_loss_prevention_inspect_template" "phi_pii_inspection" {
  parent       = "projects/${var.dev_project_id}/locations/${var.region}"
  description  = "DLP template for detecting PII and PHI in drug label conversations"
  display_name = "${var.project_name}-phi-pii-inspection"

  inspect_config {
    info_types {
      name = "PERSON_NAME"
    }
    info_types {
      name = "EMAIL_ADDRESS"
    }
    info_types {
      name = "PHONE_NUMBER"
    }
    info_types {
      name = "US_SOCIAL_SECURITY_NUMBER"
    }
    info_types {
      name = "LOCATION"
    }
    info_types {
      name = "MEDICAL_RECORD_NUMBER"
    }

    min_likelihood = "LIKELY"
  }

  depends_on = [google_project_service.services]
}

resource "google_model_armor_template" "fdatlas_security" {
  provider    = google-beta
  template_id = "${var.project_name}-security-template"
  project     = var.dev_project_id
  location    = var.region

  filter_config {
    # Responsible AI (Safety) Filters
    rai_settings {
      rai_filters {
        filter_type      = "SEXUALLY_EXPLICIT"
        confidence_level = "LOW_AND_ABOVE"
      }
      rai_filters {
        filter_type      = "HATE_SPEECH"
        confidence_level = "LOW_AND_ABOVE"
      }
      rai_filters {
        filter_type      = "HARASSMENT"
        confidence_level = "LOW_AND_ABOVE"
      }
      rai_filters {
        filter_type      = "DANGEROUS"
        confidence_level = "LOW_AND_ABOVE"
      }
    }

    # Prompt Injection and Jailbreak Filters
    pi_and_jailbreak_filter_settings {
      filter_enforcement = "ENABLED"
      confidence_level   = "LOW_AND_ABOVE"
    }

    # Malicious URI Filter
    malicious_uri_filter_settings {
      filter_enforcement = "ENABLED"
    }

    # Sensitive Data Protection (SDP)
    sdp_settings {
      advanced_config {
        inspect_template = google_data_loss_prevention_inspect_template.phi_pii_inspection.id
      }
    }
  }

  template_metadata {
    log_sanitize_operations = true
    log_template_operations = true
  }

  depends_on = [google_project_service.services]
}

output "model_armor_template_id" {
  value       = google_model_armor_template.fdatlas_security.name
  description = "The resource name of the Model Armor template"
}

output "dlp_inspect_template_id" {
  value       = google_data_loss_prevention_inspect_template.phi_pii_inspection.id
  description = "The resource name of the DLP Inspect template"
}
