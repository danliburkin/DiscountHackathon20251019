Write-Host "=== Quick Environment Check ===" -ForegroundColor Cyan

$checks = @{
    "Python" = { python --version }
    "pip" = { pip --version }
    "Node.js" = { node --version }
    "npm" = { npm --version }
    "SQLite" = { sqlite3 --version }
}

foreach ($tool in $checks.Keys) {
    try {
        $version = & $checks[$tool] 2>&1
        Write-Host "✓ $tool : $version" -ForegroundColor Green
    } catch {
        Write-Host "✗ $tool : NOT FOUND" -ForegroundColor Red
    }
}