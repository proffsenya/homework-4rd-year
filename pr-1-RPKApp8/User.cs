using System.Collections.Generic;

namespace RefactoringExample
{
    public class User
    {
        public string UserName { get; }
        public string Password { get; }
        public List<string> Roles { get; }

        public User(string userName, string password, List<string> roles)
        {
            UserName = userName;
            Password = password;
            Roles = roles;
        }

        public bool Authenticate(string inputPassword)
        {
            return Password == inputPassword;
        }

        public bool HasRole(string role)
        {
            return Roles.Contains(role);
        }

        public bool IsAdmin()
        {
            return HasRole(Role.Admin);
        }

        public bool IsEditor()
        {
            return HasRole(Role.Editor);
        }
    }
}
