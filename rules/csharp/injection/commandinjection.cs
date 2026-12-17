namespace Greenhouse.Jobs
{
    public class ReportRenderer
    {
        public void OpenViewer(string viewerCommand)
        {
            // ruleid: vygl.csharp.injection.commandinjection
            System.Diagnostics.Process.Start(viewerCommand);
        }

        public void ConvertChart(string chartFile, string toolPath)
        {
            System.Diagnostics.Process worker = new System.Diagnostics.Process();
            // ruleid: vygl.csharp.injection.commandinjection
            worker.StartInfo.FileName = toolPath;
            // ruleid: vygl.csharp.injection.commandinjection
            worker.StartInfo.Arguments = "--in " + chartFile + " --format png";
            worker.Start();
        }

        public void CompressLogs(string folderName)
        {
            var launch = new System.Diagnostics.ProcessStartInfo
            {
                // ok: vygl.csharp.injection.commandinjection
                FileName = "/usr/bin/tar",
                // ruleid: vygl.csharp.injection.commandinjection
                Arguments = "-czf logs.tgz " + folderName
            };
            launch.UseShellExecute = false;
        }

        public void PrintLabel(string printerQueue)
        {
            var launch = new System.Diagnostics.ProcessStartInfo();
            // ok: vygl.csharp.injection.commandinjection
            launch.FileName = "lpstat";
            // ruleid: vygl.csharp.injection.commandinjection
            launch.Arguments = string.Format("-p {0}", printerQueue);
        }

        public void ShowDiskUsage()
        {
            // ok: vygl.csharp.injection.commandinjection
            System.Diagnostics.Process.Start("df");

            System.Diagnostics.Process worker = new System.Diagnostics.Process();
            // ok: vygl.csharp.injection.commandinjection
            worker.StartInfo.FileName = "uptime";
            // ok: vygl.csharp.injection.commandinjection
            worker.StartInfo.Arguments = "--pretty";
            worker.Start();
        }
    }
}
