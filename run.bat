@echo off
cd /d "%~dp0"
python -m src.main -i examples/test_program.csv -o dummy.bin -t
pause