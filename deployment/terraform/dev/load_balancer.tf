# Copyright 2026 Google LLC
# Licensed under the Apache License, Version 2.0 (the "License");

# Reserve an external IP
resource "google_compute_global_address" "default" {
  name    = "${var.project_name}-ip"
  project = var.dev_project_id
}

# --- Backend API Service Config ---
resource "google_compute_region_network_endpoint_group" "serverless_neg_api" {
  name                  = "${var.project_name}-neg-api"
  network_endpoint_type = "SERVERLESS"
  region                = var.region
  project               = var.dev_project_id
  cloud_run {
    service = google_cloud_run_v2_service.backend.name
  }
}

resource "google_compute_backend_service" "api_backend" {
  name                  = "${var.project_name}-api-backend"
  protocol              = "HTTPS"
  port_name             = "http"
  timeout_sec           = 30
  project               = var.dev_project_id
  load_balancing_scheme = "EXTERNAL_MANAGED"
  enable_cdn            = false

  backend {
    group = google_compute_region_network_endpoint_group.serverless_neg_api.id
  }

  iap {
    enabled              = true
    oauth2_client_id     = var.iap_oauth2_client_id
    oauth2_client_secret = var.iap_oauth2_client_secret
  }
}

# --- Frontend UI Service Config ---
resource "google_compute_region_network_endpoint_group" "serverless_neg_ui" {
  name                  = "${var.project_name}-neg-ui"
  network_endpoint_type = "SERVERLESS"
  region                = var.region
  project               = var.dev_project_id
  cloud_run {
    service = google_cloud_run_v2_service.frontend.name
  }
}

resource "google_compute_backend_service" "ui_backend" {
  name                  = "${var.project_name}-ui-backend"
  protocol              = "HTTPS"
  port_name             = "http"
  timeout_sec           = 30
  project               = var.dev_project_id
  load_balancing_scheme = "EXTERNAL_MANAGED"
  
  # Enable Cloud CDN for static files (Disabled because it conflicts with IAP)
  enable_cdn            = false

  backend {
    group = google_compute_region_network_endpoint_group.serverless_neg_ui.id
  }

  iap {
    enabled              = true
    oauth2_client_id     = var.iap_oauth2_client_id
    oauth2_client_secret = var.iap_oauth2_client_secret
  }
}

# --- Routing ---
resource "google_compute_url_map" "default" {
  name            = "${var.project_name}-url-map"
  project         = var.dev_project_id
  default_service = google_compute_backend_service.ui_backend.id

  host_rule {
    hosts        = ["*"]
    path_matcher = "allpaths"
  }

  path_matcher {
    name            = "allpaths"
    default_service = google_compute_backend_service.ui_backend.id

    path_rule {
      paths   = ["/api", "/api/*"]
      service = google_compute_backend_service.api_backend.id
    }
  }
}

# HTTP Target Proxy
resource "google_compute_target_http_proxy" "default" {
  name    = "${var.project_name}-http-proxy"
  project = var.dev_project_id
  url_map = google_compute_url_map.default.id
}

# HTTP Forwarding Rule
resource "google_compute_global_forwarding_rule" "default" {
  name                  = "${var.project_name}-forwarding-rule"
  project               = var.dev_project_id
  target                = google_compute_target_http_proxy.default.id
  port_range            = "80"
  load_balancing_scheme = "EXTERNAL_MANAGED"
  ip_address            = google_compute_global_address.default.address
}

# --- HTTPS Setup (Required by IAP) ---

# Generate a self-signed certificate for the raw IP address
resource "tls_private_key" "default" {
  algorithm = "RSA"
  rsa_bits  = 2048
}

resource "tls_self_signed_cert" "default" {
  private_key_pem = tls_private_key.default.private_key_pem

  subject {
    common_name  = "${google_compute_global_address.default.address}.nip.io"
    organization = "FDAtlas Development"
  }

  ip_addresses = [google_compute_global_address.default.address]
  dns_names    = ["${google_compute_global_address.default.address}.nip.io"]

  validity_period_hours = 8760

  allowed_uses = [
    "key_encipherment",
    "digital_signature",
    "server_auth",
  ]
}

# Upload the certificate to Google Cloud
resource "google_compute_ssl_certificate" "default" {
  name_prefix = "${var.project_name}-cert-"
  private_key = tls_private_key.default.private_key_pem
  certificate = tls_self_signed_cert.default.cert_pem
  project     = var.dev_project_id

  lifecycle {
    create_before_destroy = true
  }
}

# HTTPS Target Proxy
resource "google_compute_target_https_proxy" "default" {
  name             = "${var.project_name}-https-proxy"
  project          = var.dev_project_id
  url_map          = google_compute_url_map.default.id
  ssl_certificates = [google_compute_ssl_certificate.default.id]
}

# HTTPS Forwarding Rule
resource "google_compute_global_forwarding_rule" "https" {
  name                  = "${var.project_name}-https-rule"
  project               = var.dev_project_id
  target                = google_compute_target_https_proxy.default.id
  port_range            = "443"
  load_balancing_scheme = "EXTERNAL_MANAGED"
  ip_address            = google_compute_global_address.default.address
}

# --- IAP Authorization Policies ---
resource "google_iap_web_backend_service_iam_binding" "ui_access" {
  project             = var.dev_project_id
  web_backend_service = google_compute_backend_service.ui_backend.name
  role                = "roles/iap.httpsResourceAccessor"
  members = [
    "user:admin@marciliofm.altostrat.com",
    "user:marciliofm@google.com",
    "domain:marciliofm.altostrat.com",
  ]
}

resource "google_iap_web_backend_service_iam_binding" "api_access" {
  project             = var.dev_project_id
  web_backend_service = google_compute_backend_service.api_backend.name
  role                = "roles/iap.httpsResourceAccessor"
  members = [
    "user:admin@marciliofm.altostrat.com",
    "user:marciliofm@google.com",
    "domain:marciliofm.altostrat.com",
  ]
}

# Outputs
output "load_balancer_ip" {
  value       = google_compute_global_address.default.address
  description = "The external IP address of the load balancer"
}

output "iap_audience_api" {
  value = "/projects/${data.google_project.project.number}/global/backendServices/${google_compute_backend_service.api_backend.generated_id}"
}
