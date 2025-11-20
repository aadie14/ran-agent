@echo off
echo Starting Frontend HTTP Server...
echo.
echo The frontend will be available at: http://localhost:8080
echo Open this URL in your browser instead of opening index.html directly
echo.
echo Press Ctrl+C to stop the server
echo.
cd /d %~dp0
python -m http.server 8080

