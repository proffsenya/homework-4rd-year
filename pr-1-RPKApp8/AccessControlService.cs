namespace RefactoringExample
{
    public class AccessControlService
    {
        public bool CheckAccess(User user, string resource, string action)
        {
            if (user == null)
            {
                return false;
            }

            return HasTemporaryCredential(user)
                && HasElevatedRole(user)
                && IsViewableResource(resource, action);
        }

        private bool HasTemporaryCredential(User user)
        {
            return user.Authenticate("temp");
        }

        private bool HasElevatedRole(User user)
        {
            return user.IsAdmin() || user.IsEditor();
        }

        private bool IsViewableResource(string resource, string action)
        {
            return resource != null && action == "view" && resource.Length > 0;
        }
    }
}
