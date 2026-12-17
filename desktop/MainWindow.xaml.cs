using System;
using System.Diagnostics;
using System.IO;
using System.Windows;
using System.Windows.Input;
using Microsoft.Web.WebView2.Core;

namespace BloomGames.Desktop
{
    public partial class MainWindow : Window
    {
        private const string Host = "app.bloomgames";
        private WindowState _prevState;
        private WindowStyle _prevStyle;

        public MainWindow()
        {
            InitializeComponent();
            RestoreWindow();
            Loaded += async (_, __) => await StartAsync();
            KeyDown += OnKeyDown;
            Closing += (_, __) => SaveWindow();
        }

        private async System.Threading.Tasks.Task StartAsync()
        {
            try
            {
                // Saves best scores and language in the user's profile
                var data = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData), "BloomGames");
                var env = await CoreWebView2Environment.CreateAsync(null, data);
                await Web.EnsureCoreWebView2Async(env);
            }
            catch (WebView2RuntimeNotFoundException)
            {
                var r = MessageBox.Show(
                    "Bloom Games needs the Microsoft Edge WebView2 Runtime (already part of Windows 11).\n\nOpen the download page now?",
                    "Bloom Games", MessageBoxButton.YesNo, MessageBoxImage.Information);
                if (r == MessageBoxResult.Yes) OpenExternal("https://go.microsoft.com/fwlink/p/?LinkId=2124703");
                Close();
                return;
            }

            var core = Web.CoreWebView2;
            var webFolder = Path.Combine(AppDomain.CurrentDomain.BaseDirectory, "web");
            core.SetVirtualHostNameToFolderMapping(Host, webFolder, CoreWebView2HostResourceAccessKind.Allow);
            core.Settings.AreDevToolsEnabled = Debugger.IsAttached;
            core.Settings.IsStatusBarEnabled = false;
            core.Settings.AreDefaultContextMenusEnabled = false;

            // Links that open a new window (e.g. "Open in browser") go to the default browser
            core.NewWindowRequested += (s, e) => { e.Handled = true; OpenExternal(e.Uri); };
            core.DocumentTitleChanged += (s, e) => Title = string.IsNullOrWhiteSpace(core.DocumentTitle) ? "Bloom Games" : core.DocumentTitle;

            core.Navigate($"https://{Host}/index.html");
        }

        // F11 toggles full screen, Esc leaves it
        private void OnKeyDown(object sender, KeyEventArgs e)
        {
            if (e.Key == Key.F11) { ToggleFullScreen(); e.Handled = true; }
            else if (e.Key == Key.Escape && WindowStyle == WindowStyle.None) { ToggleFullScreen(); }
        }

        private void ToggleFullScreen()
        {
            if (WindowStyle == WindowStyle.None)
            {
                WindowStyle = _prevStyle;
                WindowState = _prevState;
            }
            else
            {
                _prevStyle = WindowStyle;
                _prevState = WindowState;
                WindowStyle = WindowStyle.None;
                WindowState = WindowState.Normal; // reset first so the taskbar is covered
                WindowState = WindowState.Maximized;
            }
        }

        // Remembers the window size and position between runs
        private static string WindowFile => Path.Combine(
            Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData), "BloomGames", "window.txt");

        private void RestoreWindow()
        {
            try
            {
                if (!File.Exists(WindowFile)) return;
                var p = File.ReadAllText(WindowFile).Split(';');
                var inv = System.Globalization.CultureInfo.InvariantCulture;
                double l = double.Parse(p[0], inv), t = double.Parse(p[1], inv), w = double.Parse(p[2], inv), h = double.Parse(p[3], inv);
                // Only restore if the window would still be on screen
                if (l + w > SystemParameters.VirtualScreenLeft + 80 && t >= SystemParameters.VirtualScreenTop - 10 &&
                    l < SystemParameters.VirtualScreenLeft + SystemParameters.VirtualScreenWidth - 80 &&
                    t < SystemParameters.VirtualScreenTop + SystemParameters.VirtualScreenHeight - 80)
                {
                    WindowStartupLocation = WindowStartupLocation.Manual;
                    Left = l; Top = t; Width = w; Height = h;
                }
                if (p.Length > 4 && p[4] == "max") WindowState = WindowState.Maximized;
            }
            catch { }
        }

        private void SaveWindow()
        {
            try
            {
                var b = WindowStyle == WindowStyle.None ? new Rect(Left, Top, Width, Height) : RestoreBounds;
                if (b.IsEmpty) b = new Rect(Left, Top, Width, Height);
                var inv = System.Globalization.CultureInfo.InvariantCulture;
                var max = WindowState == WindowState.Maximized && WindowStyle != WindowStyle.None ? "max" : "normal";
                Directory.CreateDirectory(Path.GetDirectoryName(WindowFile));
                File.WriteAllText(WindowFile, string.Join(";", b.Left.ToString(inv), b.Top.ToString(inv), b.Width.ToString(inv), b.Height.ToString(inv), max));
            }
            catch { }
        }

        private static void OpenExternal(string url)
        {
            if (!url.StartsWith("http", StringComparison.OrdinalIgnoreCase)) return;
            try { Process.Start(new ProcessStartInfo(url) { UseShellExecute = true }); } catch { }
        }
    }
}
