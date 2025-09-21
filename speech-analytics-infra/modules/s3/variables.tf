variable "bucket_name" {
  type        = string
  description = "Nombre del bucket S3"
}

variable "force_destroy" {
  type    = bool
  default = true
  description = "Establezca true para que dev permita eliminar depósitos que no estén vacíos."
}

variable "versioning" {
  type    = bool
  default = false
}

variable "tags" {
  type    = map(string)
  default = {}
}
