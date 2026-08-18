Set objFSO = CreateObject("Scripting.FileSystemObject")
strPath = objFSO.GetParentFolderName(WScript.ScriptFullName)

Set WshShell = CreateObject("WScript.Shell")

' Khởi chạy Llama-server (1.5B) ẩn
WshShell.Run "cmd /c cd /d """ & strPath & """ && .\start_llama_1.5B.bat", 0, False

' Khởi chạy Python Daemon (main.py) ẩn
WshShell.Run "cmd /c cd /d """ & strPath & """ && .\venv\Scripts\python.exe main.py", 0, False
