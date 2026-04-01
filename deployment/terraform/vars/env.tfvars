# Project name used for resource naming
project_name = "fdatlas-gcp"

# Your Production Google Cloud project id
prod_project_id = "fdatlas-gcp-prod-1773937740"

# Your Staging / Test Google Cloud project id
staging_project_id = "fdatlas-gcp-staging-1773937740"

# Your Google Cloud project ID that will be used to host the Cloud Build pipelines.
cicd_runner_project_id = "fdatlas-gcp-cicd-1773937740"
# Name of the host connection you created in Cloud Build
host_connection_name = "git-fdatlas-gcp"
github_pat_secret_id = "your-github_pat_secret_id"

repository_owner = "Your GitHub organization or username."

# Name of the repository you added to Cloud Build
repository_name = "fdatlas-gcp"

# The Google Cloud region you will use to deploy the infrastructure
region = "us-central1"
#The value can only be one of "global", "us" and "eu".
data_store_region = "us"

gemini_region    = "us-central1"
anthropic_region = "us-east5"
