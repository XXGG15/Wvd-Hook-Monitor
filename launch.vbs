Set fso = CreateObject("Scripting.FileSystemObject")
Set sh = CreateObject("WScript.Shell")
folder = fso.GetParentFolderName(WScript.ScriptFullName)
script = folder & "\rumble_pad_monitor.py"
pyw = sh.ExpandEnvironmentStrings("%LocalAppData%") & "\Python\pythoncore-3.14-64\pythonw.exe"
py = sh.ExpandEnvironmentStrings("%LocalAppData%") & "\Python\pythoncore-3.14-64\python.exe"
If fso.FileExists(pyw) Then
  exe = pyw
ElseIf fso.FileExists(py) Then
  exe = py
Else
  exe = "python.exe"
End If
If Not fso.FileExists(script) Then
  MsgBox "Missing rumble_pad_monitor.py", 16, "Wizdary"
  WScript.Quit 1
End If
sh.CurrentDirectory = folder
sh.Run """" & exe & """ """ & script & """", 0, False
