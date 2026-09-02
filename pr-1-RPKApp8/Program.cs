using System;
using System.Collections.Generic;

namespace RefactoringExample
{
    class Program
    {
        static void Main(string[] args)
        {
            Console.WriteLine("starting user management system...");

            var user = new User("adminUser", "secret123", new List<string> { "admin", "user" });

            var isAuthenticated = user.Authenticate("secret123");
            Console.WriteLine($"user authenticated: {isAuthenticated}");

            Console.WriteLine($"is admin: {user.IsAdmin()}");
            Console.WriteLine($"is editor: {user.IsEditor()}");

            var renderer = new DashboardRenderer();
            renderer.RenderDashboard(user);

            var accessControl = new AccessControlService();
            var hasAccess = accessControl.CheckAccess(user, "reports", "view");
            Console.WriteLine($"has access to reports: {hasAccess}");

            var profileService = new UserProfileService();
            var profile = profileService.GetProfile(1);
            Console.WriteLine($"user profile: {profile["name"]}");

            var dataReceiver = new DataReceiver();
            dataReceiver.ReceiveData(new Dictionary<string, object> { { "test", "data" } });

            Console.WriteLine($"password in plain text: {user.Password}"); // опасно!

            TestDifferentUsers();

            Console.WriteLine("application completed.");
        }

        static void TestDifferentUsers()
        {
            Console.WriteLine("\n--- testing different users ---");

            var admin = new User("admin", "admin123", new List<string> { "admin" });
            var editor = new User("editor", "editor123", new List<string> { "editor" });
            var user = new User("user", "user123", new List<string> { "user" });

            var renderer = new DashboardRenderer();

            Console.WriteLine("\nadmin dashboard:");
            renderer.RenderDashboard(admin);

            Console.WriteLine("\neditor dashboard:");
            renderer.RenderDashboard(editor);

            Console.WriteLine("\nregular user dashboard:");
            renderer.RenderDashboard(user);
        }
    }
}
