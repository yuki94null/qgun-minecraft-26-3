$ErrorActionPreference = 'Stop'
$java = (Get-Command java).Source
$jdk = Get-ChildItem 'C:\Program Files\Microsoft' -Directory -Filter 'jdk-25*' |
    Sort-Object Name -Descending | Select-Object -First 1
if ($jdk) { $java = Join-Path $jdk.FullName 'bin\java.exe' }

Push-Location $PSScriptRoot
try {
    python ..\src\build.py
    if ($LASTEXITCODE) { throw 'Data pack generation failed' }
    $packFolder = Join-Path $PSScriptRoot 'packs'
    $testPack = Join-Path $packFolder 'qgverify'
    $resources = Join-Path $testPack 'data\qgverify\test_instance'
    New-Item -ItemType Directory -Path $resources -Force | Out-Null
    Copy-Item ..\qgun-26.3.zip (Join-Path $packFolder 'qgun-26.3.zip') -Force
    Copy-Item ..\datapack\pack.mcmeta (Join-Path $testPack 'pack.mcmeta') -Force
    '{"type":"minecraft:function","environment":"minecraft:default","function":"minecraft:always_pass","max_ticks":120,"required":true,"setup_ticks":3,"structure":"minecraft:empty"}' |
        Set-Content -Encoding utf8 (Join-Path $resources 'smoke.json')
    $server = Join-Path $PSScriptRoot 'versions\26.3\server-26.3.jar'
    if (!(Test-Path $server)) {
        & $java '-DbundlerMainClass=net.minecraft.gametest.Main' -jar server.jar --help
        if ($LASTEXITCODE) { throw 'Minecraft server unpacking failed' }
    }
    $classpath = (@($server) + @(Get-ChildItem .\libraries -Recurse -Filter *.jar | ForEach-Object FullName)) -join ';'
    $world = Join-Path $PSScriptRoot ('gametest-' + [guid]::NewGuid().ToString('N'))
    & $java -Xmx2G -cp $classpath QGunTest.java --universe $world --packs $packFolder --tests 'qgverify:*' --report .\report.xml *> .\run.log
    $status = $LASTEXITCODE
    Get-Content .\run.log | Select-String 'ERROR|Caused by|Exception|FAILED|passed|did not|load function|Included|now running|minecraft:'
    if ($status -or (Select-String -Path .\run.log -Pattern 'Failed to load function|Could not instantiate|Couldn.t load tag|Failed to execute')) {
        throw "Minecraft 26.3 verification failed ($status). See verification/run.log."
    }
} finally {
    Pop-Location
}


