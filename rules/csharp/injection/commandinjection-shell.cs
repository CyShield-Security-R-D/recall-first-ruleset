using System.Diagnostics;

class ShellCommandLines
{
    static void StartWithShell(string host)
    {
        // ruleid: vygl.csharp.injection.commandinjection-shell
        Process.Start("cmd.exe", "/c ping " + host);
    }

    static void StartInfoCtor(string script)
    {
        // ruleid: vygl.csharp.injection.commandinjection-shell
        var psi = new ProcessStartInfo("/bin/bash", $"-c \"{script}\"");
        Process.Start(psi);
    }

    static void Initializer(string name)
    {
        var psi = new ProcessStartInfo
        {
            FileName = "powershell.exe",
            // ruleid: vygl.csharp.injection.commandinjection-shell
            Arguments = "-Command Get-Item " + name,
            UseShellExecute = false
        };
        Process.Start(psi);
    }

    static void AssignedInBranch(string toolPath, string toolArgs, bool wrap)
    {
        var startInfo = new ProcessStartInfo() { UseShellExecute = false };
        if (wrap)
        {
            startInfo.FileName = "cmd.exe";
            string runCommand = $"\"{toolPath}\" {toolArgs}";
            // ruleid: vygl.csharp.injection.commandinjection-shell
            startInfo.Arguments = $"/C chcp 65001 >nul 2>&1 && {runCommand}";
        }
        else
        {
            // direct execution: the argument string is not re-parsed by a shell
            startInfo.FileName = toolPath;
            // ok: vygl.csharp.injection.commandinjection-shell
            startInfo.Arguments = toolArgs;
        }
        Process.Start(startInfo);
    }

    static void ShellWithConstantCommand()
    {
        // ok: vygl.csharp.injection.commandinjection-shell
        Process.Start("cmd.exe", "/c ver");

        var psi = new ProcessStartInfo();
        psi.FileName = "/bin/sh";
        // ok: vygl.csharp.injection.commandinjection-shell
        psi.Arguments = "-c uptime";
        Process.Start(psi);
    }

    static void DirectExecutable(string file)
    {
        // ok: vygl.csharp.injection.commandinjection-shell
        Process.Start("convert.exe", "-resize 50% " + file);

        var psi = new ProcessStartInfo
        {
            FileName = "git",
            // ok: vygl.csharp.injection.commandinjection-shell
            Arguments = "log -- " + file
        };
        Process.Start(psi);
    }

    static void OtherObjectIsShell(string file)
    {
        var shellInfo = new ProcessStartInfo();
        shellInfo.FileName = "cmd.exe";
        shellInfo.Arguments = "/c ver";
        var toolInfo = new ProcessStartInfo();
        toolInfo.FileName = "convert.exe";
        // ok: vygl.csharp.injection.commandinjection-shell
        toolInfo.Arguments = file;
    }

    // review: shell named as the constructor argument, command line in the initializer
    static void CtorPlusInitializer(string dir)
    {
        // ruleid: vygl.csharp.injection.commandinjection-shell
        var psi = new ProcessStartInfo("cmd.exe") { Arguments = "/c dir " + dir, UseShellExecute = false };
        Process.Start(psi);

        // ok: vygl.csharp.injection.commandinjection-shell
        var tool = new ProcessStartInfo("robocopy.exe") { Arguments = dir + " D:\\backup" };
        Process.Start(tool);
    }
}
