$content = Get-Content 'Main.xaml' -Raw
$matches = [regex]::Matches($content, '\[(.*?)\]')
foreach ($m in $matches) {
    $expr = $m.Groups[1].Value
    $open = ($expr.ToCharArray() | Where-Object { $_ -eq '(' }).Count
    $close = ($expr.ToCharArray() | Where-Object { $_ -eq ')' }).Count
    if ($open -ne $close) {
        Write-Output "Mismatch in: $($m.Value)"
    }
}
