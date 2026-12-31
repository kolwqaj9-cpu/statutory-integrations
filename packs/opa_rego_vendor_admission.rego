package statutory.admission

default allow = false

allow {
  input.vendor.debarred == false
  input.vendor.lien_hits == 0
}
