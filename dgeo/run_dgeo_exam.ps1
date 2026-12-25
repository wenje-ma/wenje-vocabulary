param([string]$Script = "apply_dgeo_exam.py", [Parameter(ValueFromRemainingArguments = $true)] $Rest)

Add-Type -TypeDefinition @'
using System;
using System.Runtime.InteropServices;
public class PyLauncherDg {
  [DllImport("python313.dll", CallingConvention = CallingConvention.Cdecl, CharSet = CharSet.Unicode)]
  public static extern int Py_Main(int argc,
    [MarshalAs(UnmanagedType.LPArray, ArraySubType = UnmanagedType.LPWStr)] string[] argv);
}
'@

Set-Location "D:\Anki"
$base = Split-Path -Parent $MyInvocation.MyCommand.Path
$full = if ([System.IO.Path]::IsPathRooted($Script)) { $Script } else { Join-Path $base $Script }
$argv = @("python") + @($full) + @($Rest)
$code = [PyLauncherDg]::Py_Main($argv.Count, $argv)
exit $code
