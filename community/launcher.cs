// SPDX-License-Identifier: MPL-2.0
using System;
using System.IO;
using System.Diagnostics;
using System.Windows.Forms;

internal static class Launcher {
    [STAThread]
    static int Main(string[] args) {
        string root = AppDomain.CurrentDomain.BaseDirectory;
        bool console = (args.Length == 1 && args[0] == "--console") ||
                       File.Exists(Path.Combine(root, "console-only"));
        try {
            var info = new ProcessStartInfo(
                Path.Combine(root, "runtime", console ? "python.exe" : "pythonw.exe"),
                "-B -X utf8 -m fauja.community_" + (console ? "console" : "ide"));
            info.UseShellExecute = false;
            info.WorkingDirectory = root;
            Process.Start(info);
            return 0;
        } catch (Exception ex) {
            MessageBox.Show(ex.Message, "FAUJA", MessageBoxButtons.OK, MessageBoxIcon.Error);
            return 1;
        }
    }
}
