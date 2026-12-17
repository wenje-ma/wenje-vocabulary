param([string]$Script = "rebuild_fa_hw.py")

Add-Type -TypeDefinition @'
using System;
using System.Runtime.InteropServices;
public class PyLauncherFa {
  [DllImport("python313.dll", CallingConvention = CallingConvention.Cdecl, CharSet = CharSet.Unicode)]
  public static extern int Py_Main(int argc,
    [MarshalAs(UnmanagedType.LPArray, ArraySubType = UnmanagedType.LPWStr)] string[] argv);
}
'@

Set-Location "D:\Anki"
$base = Split-Path -Parent $MyInvocation.MyCommand.Path
$full = if ([System.IO.Path]::IsPathRooted($Script)) { $Script } else { Join-Path $base $Script }
$code = [PyLauncherFa]::Py_Main(2, @("python", $full))
exit $code
