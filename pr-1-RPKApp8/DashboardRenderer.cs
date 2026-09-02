using System;

namespace RefactoringExample
{
    public class DashboardRenderer
    {
        public void RenderDashboard(User user)
        {
            Console.WriteLine("=== DASHBOARD ===");

            if (user.IsAdmin())
            {
                RenderAdminDashboard();
                RenderUserStatistics();
                RenderSystemMetrics();
                RenderFinancialReports();
            }
            else if (user.IsEditor())
            {
                RenderEditorDashboard();
                RenderContentManagement();
                RenderUserStatistics();
            }
            else
            {
                RenderUserDashboard();
            }

            RenderCommonElements();
            RenderFooter();
        }

        private void RenderAdminDashboard()
        {
            Console.WriteLine("admin dashboard content");
        }

        private void RenderEditorDashboard()
        {
            Console.WriteLine("editor dashboard content");
        }

        private void RenderUserDashboard()
        {
            Console.WriteLine("user dashboard content");
        }

        private void RenderUserStatistics()
        {
            Console.WriteLine("user statistics");
        }

        private void RenderSystemMetrics()
        {
            Console.WriteLine("system metrics");
        }

        private void RenderFinancialReports()
        {
            Console.WriteLine("financial reports");
        }

        private void RenderContentManagement()
        {
            Console.WriteLine("content management");
        }

        private void RenderCommonElements()
        {
            Console.WriteLine("common elements");
        }

        private void RenderFooter()
        {
            Console.WriteLine("footer content");
        }
    }
}
