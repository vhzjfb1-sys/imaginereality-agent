# 인스타 토큰을 .env 에 저장 (화면에 표시하지 않음)
$ErrorActionPreference = "Stop"
$envPath = Join-Path (Split-Path $PSScriptRoot -Parent) ".env"
Write-Host ""
Write-Host "  메타 페이지에서 복사한 토큰을 붙여 넣고 Enter 를 누르세요." -ForegroundColor Yellow
Write-Host "  (붙여 넣기: 마우스 오른쪽 클릭 또는 Ctrl+V / 글자는 * 로 보여요)" -ForegroundColor Gray
Write-Host ""
$sec = Read-Host "  토큰" -AsSecureString
$t = [Runtime.InteropServices.Marshal]::PtrToStringAuto([Runtime.InteropServices.Marshal]::SecureStringToBSTR($sec)).Trim()
if ($t.Length -lt 50) { Write-Host "`n  토큰이 너무 짧아요($($t.Length)자). 복사가 됐는지 확인하고 다시 실행해 주세요." -ForegroundColor Red; Read-Host "  Enter 로 닫기"; exit 1 }
$lines = @("# 상상의 힘 인스타 발행용 (이 파일은 GitHub에 올라가지 않아요)", "IG_USER_ID=17841480573372144", "IG_ACCESS_TOKEN=$t")
[IO.File]::WriteAllLines($envPath, $lines, (New-Object Text.UTF8Encoding $false))
Write-Host "`n  저장했어요 ($($t.Length)자). 이 창은 닫아도 돼요." -ForegroundColor Green
Read-Host "  Enter 로 닫기"
