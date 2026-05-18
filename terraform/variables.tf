variable "project_name" {
  description = "Name of the DevOps lab project."
  type        = string
  default     = "test-folder-devops"
}

variable "environment" {
  description = "Deployment environment name."
  type        = string
  default     = "dev"
}
