# ECB + Dual-Track TDD — harness runner (skeleton)
param(
    [ValidateSet("all", "customer", "developer", "p0")]
    [string]$Track = "all"
)

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

switch ($Track) {
    "customer" { pytest -m customer @args }
    "developer" { pytest -m developer @args }
    "p0" { pytest -m "customer and p0" @args }
    default { pytest @args }
}
