// SPDX-License-Identifier: MPL-2.0
using System;
using System.Diagnostics;
using System.IO;
using System.IO.Compression;
using System.Net;
using System.Security.Cryptography;
using System.Windows.Forms;

// The local preview also works from removable media. The payload must match this build.
internal static class Setup {
    const string Expected = "__PAYLOAD_SHA256__";
    const string BaseUrl = "__BASE_URL__";

    [STAThread]
    static int Main(string[] args) {
        bool verify = args.Length == 1 && args[0] == "--verify";
        string folder = AppDomain.CurrentDomain.BaseDirectory;
        string tmp = Path.Combine(Path.GetTempPath(), "FAUJA-" + Guid.NewGuid().ToString("N"));
        try {
            Directory.CreateDirectory(tmp);
            string archive = Path.Combine(folder, "FAUJA.zip");
            Stream bundled = typeof(Setup).Assembly.GetManifestResourceStream("FAUJA.zip");
            if (bundled == null && !File.Exists(archive) && BaseUrl.Length != 0) {
                archive = Path.Combine(tmp, "FAUJA.zip");
                using (var web = new WebClient()) web.DownloadFile(BaseUrl + "FAUJA.zip", archive);
            }
            string app = Path.Combine(tmp, "app");
            using (var file = bundled ?? (Stream)File.OpenRead(archive))
            using (var sha = SHA256.Create()) {
                string hash = BitConverter.ToString(sha.ComputeHash(file)).Replace("-", "").ToLowerInvariant();
                if (hash != Expected) throw new InvalidDataException("FAUJA.zip · Archive invalide / Invalid archive");
                file.Position = 0;
                using (var zip = new ZipArchive(file, ZipArchiveMode.Read)) zip.ExtractToDirectory(app);
            }
            File.WriteAllText(Path.Combine(app, "source.txt"),
                              bundled == null ? folder : typeof(Setup).Assembly.Location);
            var info = new ProcessStartInfo(Path.Combine(app, "runtime", "pythonw.exe"),
                                             "-B -X utf8 -m fauja.community_install" + (verify ? " --verify" : ""));
            info.WorkingDirectory = app;
            info.UseShellExecute = false;
            if (verify) {
                info.EnvironmentVariables["FAUJA_COMMUNITY_HOME"] = Path.Combine(tmp, "verify");
                info.EnvironmentVariables["QT_QPA_PLATFORM"] = "offscreen";
            }
            using (Process install = Process.Start(info)) {
                install.WaitForExit();
                if (!verify && install.ExitCode != 0)
                    MessageBox.Show("Démarrage impossible / Could not start setup (" + install.ExitCode + ")",
                                    "FAUJA", MessageBoxButtons.OK, MessageBoxIcon.Error);
                return install.ExitCode;
            }
        } catch (Exception ex) {
            if (verify) return 2;
            MessageBox.Show(ex.Message, "FAUJA", MessageBoxButtons.OK, MessageBoxIcon.Error);
            return 1;
        } finally {
            try { if (Directory.Exists(tmp)) Directory.Delete(tmp, true); } catch (IOException) {}
        }
    }
}
