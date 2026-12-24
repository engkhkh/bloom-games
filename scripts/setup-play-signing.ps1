<#
  Bloom Games – one-time Google Play signing setup (Windows PowerShell)

  What it does:
    1. Uses your existing Bloom Merge key (%USERPROFILE%\bloom-merge-signing\bloom-merge.jks, alias "bloom"),
       after checking that the password you type is right.
       If you have forgotten that password, it can make a NEW key just for Bloom Games instead
       (%USERPROFILE%\bloom-games-signing\bloom-games.jks). Bloom Games is a new app, so either is fine.
    2. Adds the 4 secrets GitHub needs to build the signed Play bundle (bloom-games-play.aab):
       ANDROID_KEYSTORE_BASE64, ANDROID_KEYSTORE_PASSWORD, ANDROID_KEY_ALIAS, ANDROID_KEY_PASSWORD
       - automatically, if the GitHub CLI (gh) is installed and logged in
       - otherwise it copies the long one to your clipboard and tells you what to paste on GitHub

  Run it from the Bloom-Games folder:
    powershell -ExecutionPolicy Bypass -File scripts\setup-play-signing.ps1

  Your password is typed only into this window. It is not saved anywhere.
  BACK UP the .jks file and your password (e.g. a USB stick + a password manager).
  If you lose them you can never update the app on Google Play.
#>

$ErrorActionPreference = 'Stop'
$Repo = 'engkhkh/bloom-games'

function Find-Keytool {
  $cmd = Get-Command keytool -ErrorAction SilentlyContinue
  if ($cmd) { return $cmd.Source }
  $candidates = @(
    "$env:JAVA_HOME\bin\keytool.exe",
    "$env:ProgramFiles\Android\Android Studio\jbr\bin\keytool.exe",
    "$env:ProgramFiles\Android\Android Studio\jre\bin\keytool.exe"
  ) + (Get-ChildItem "$env:USERPROFILE\.jdks\*\bin\keytool.exe" -ErrorAction SilentlyContinue | ForEach-Object FullName) `
    + (Get-ChildItem "$env:ProgramFiles\Java\*\bin\keytool.exe" -ErrorAction SilentlyContinue | ForEach-Object FullName) `
    + (Get-ChildItem "$env:ProgramFiles\Eclipse Adoptium\*\bin\keytool.exe" -ErrorAction SilentlyContinue | ForEach-Object FullName)
  foreach ($c in $candidates) { if ($c -and (Test-Path $c)) { return $c } }
  throw "keytool not found. Install Android Studio (it includes Java), then run this script again."
}

function To-Plain($secure) {
  [Runtime.InteropServices.Marshal]::PtrToStringAuto([Runtime.InteropServices.Marshal]::SecureStringToBSTR($secure))
}

function Read-NewPassword {
  while ($true) {
    $pa = To-Plain (Read-Host 'Choose a password for the new key (at least 6 characters)' -AsSecureString)
    $pb = To-Plain (Read-Host 'Type it again' -AsSecureString)
    if ($pa.Length -lt 6) { Write-Host 'Too short, try again.' -ForegroundColor Yellow; continue }
    if ($pa -ne $pb) { Write-Host 'The two passwords are different, try again.' -ForegroundColor Yellow; continue }
    return $pa
  }
}

# True if $pass opens the keystore
function Test-KeystorePassword($keytool, $jks, $pass) {
  $ErrorActionPreference = 'Continue'   # a wrong password must not stop the script
  try { & $keytool -list -keystore $jks -storepass $pass *> $null } catch { return $false }
  return ($LASTEXITCODE -eq 0)
}

Write-Host "`n=== Bloom Games: Google Play signing setup ===`n" -ForegroundColor Green
$keytool = Find-Keytool

$OldJks = Join-Path $env:USERPROFILE 'bloom-merge-signing\bloom-merge.jks'
$NewDir = Join-Path $env:USERPROFILE 'bloom-games-signing'
$NewJks = Join-Path $NewDir 'bloom-games.jks'
$Jks = $null; $Alias = $null; $Password = $null

if (Test-Path $NewJks) {
  # A Bloom Games key was already made by an earlier run: keep using it
  Write-Host "Using your Bloom Games key: $NewJks"
  for ($i = 1; $i -le 3 -and -not $Jks; $i++) {
    $p = To-Plain (Read-Host 'Enter its password' -AsSecureString)
    if (Test-KeystorePassword $keytool $NewJks $p) { $Jks = $NewJks; $Alias = 'bloomgames'; $Password = $p }
    else { Write-Host 'That password does not open the key.' -ForegroundColor Yellow }
  }
  if (-not $Jks) { throw 'Wrong password 3 times. Run the script again when you have it.' }
}
elseif (Test-Path $OldJks) {
  Write-Host "Found your Bloom Merge key: $OldJks (alias: bloom)"
  Write-Host 'Type the password you chose when you set up Bloom Merge signing.'
  Write-Host '(Press Enter on an empty password to skip and make a new Bloom Games key instead.)'
  for ($i = 1; $i -le 3 -and -not $Jks; $i++) {
    $p = To-Plain (Read-Host 'Bloom Merge key password' -AsSecureString)
    if ($p -eq '') { break }
    if (Test-KeystorePassword $keytool $OldJks $p) { $Jks = $OldJks; $Alias = 'bloom'; $Password = $p; Write-Host 'Password is correct.' -ForegroundColor Green }
    else { Write-Host 'That password does not open the key, try again.' -ForegroundColor Yellow }
  }
}

if (-not $Jks) {
  Write-Host "`nMaking a new key just for Bloom Games." -ForegroundColor Cyan
  $Password = Read-NewPassword
  New-Item -ItemType Directory -Force -Path $NewDir | Out-Null
  & $keytool -genkeypair -v -keystore $NewJks -alias 'bloomgames' -keyalg RSA -keysize 2048 -validity 10000 `
    -storepass $Password -keypass $Password -dname 'CN=Bloom Games, OU=Games, O=Bloom Games, C=SA' | Out-Null
  if (-not (Test-Path $NewJks)) { throw 'keytool did not create the key.' }
  $Jks = $NewJks; $Alias = 'bloomgames'
  Write-Host "Key created: $NewJks" -ForegroundColor Green
}

$b64 = [Convert]::ToBase64String([IO.File]::ReadAllBytes($Jks))
$secrets = [ordered]@{
  'ANDROID_KEYSTORE_BASE64'   = $b64
  'ANDROID_KEYSTORE_PASSWORD' = $Password
  'ANDROID_KEY_ALIAS'         = $Alias
  'ANDROID_KEY_PASSWORD'      = $Password
}

$gh = Get-Command gh -ErrorAction SilentlyContinue
$ghReady = $false
if ($gh) {
  # gh writes "not logged in" to stderr; in Windows PowerShell 5.1 that must not stop the script
  $ErrorActionPreference = 'Continue'
  try { & gh auth status *> $null; $ghReady = ($LASTEXITCODE -eq 0) } catch { $ghReady = $false }
  $ErrorActionPreference = 'Stop'
}

if ($ghReady) {
  foreach ($k in $secrets.Keys) {
    $secrets[$k] | & gh secret set $k --repo $Repo | Out-Null
    Write-Host "  secret $k added" -ForegroundColor Green
  }
  Write-Host "`nDone! The next GitHub build will include bloom-games-play.aab for Google Play." -ForegroundColor Green
} else {
  Set-Clipboard -Value $b64
  Write-Host "`nGitHub CLI (gh) is not installed or not logged in, so add the secrets by hand:" -ForegroundColor Yellow
  Write-Host "  Open https://github.com/$Repo/settings/secrets/actions -> 'New repository secret'"
  Write-Host "  1. ANDROID_KEYSTORE_BASE64   = already copied to your clipboard: just paste"
  Write-Host "  2. ANDROID_KEYSTORE_PASSWORD = the password you just typed"
  Write-Host "  3. ANDROID_KEY_ALIAS         = $Alias"
  Write-Host "  4. ANDROID_KEY_PASSWORD      = the password you just typed"
}

Write-Host "`nIMPORTANT: back up $(Split-Path $Jks) and your password somewhere safe." -ForegroundColor Cyan
