@echo off
setlocal
cd /d "%~dp0.."
call tools\vsenv.bat || exit /b 1
if not exist build\v4\version.dll call build.bat
if not exist build\v4\version.dll exit /b 1
cl /nologo /W3 /EHsc /std:c++20 /MT /Fobuild\v4\host.obj /Febuild\v4\host.exe tests\host.cpp || exit /b 1
cl /nologo /W3 /EHsc /std:c++20 /MT /Fobuild\v4\catalog.obj /Febuild\v4\catalog.exe tests\catalog.cpp || exit /b 1
build\v4\catalog.exe || exit /b 1
python -B tests\checker.py || exit /b 1
python -B tests\integration.py %*
exit /b %errorlevel%
